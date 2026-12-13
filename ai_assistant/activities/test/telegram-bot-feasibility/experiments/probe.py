"""Run one step of the Telegram communication experiment.

    python probe.py connect | voice | card | interact | zorba | failure

The token comes from TELEGRAM_BOT_TOKEN or a hidden prompt. Only the private
chat in TELEGRAM_CHAT_ID takes part; other chats are ignored and counted.
Every Bot API call is written, without identities, to runs/<time>-<step>.jsonl.
See README.md for the experiment path.
"""

import argparse
import getpass
import io
import json
import os
import sys
import time
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Protocol

from channel import (
    ButtonPlacement,
    Incoming,
    IncomingText,
    IncomingVoice,
    TelegramChannel,
    Text,
    Unsupported,
    Voice,
)
from sajelly import ACCOUNT, SajellyReview, account_card
from telegram_api import BotApi, TelegramFailure, sanitize
from zorba import ZorbaHandover

HERE = Path(__file__).parent
RUNS = HERE / "runs"
SUMMARY = RUNS / "summary.ogg"
UNREACHABLE_HOST = "10.255.255.1"  # Non-routable: connecting never succeeds.


class Conversation(Protocol):
    def start(self) -> None: ...

    def handle(self, incoming: Incoming) -> bool: ...


class Probe:
    def __init__(self, options: argparse.Namespace) -> None:
        self.options = options
        RUNS.mkdir(exist_ok=True)
        stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
        self.log_path = RUNS / f"{stamp}-{options.step}.jsonl"
        self.token = "" if options.dry_run else _token()
        self.chat_id = _chat_id()
        if self.chat_id is None and options.dry_run:
            self.chat_id = 0

    def api(self, **overrides: Any) -> BotApi:
        if self.options.dry_run:
            return DryRunApi()
        settings: dict[str, Any] = {"deadline_seconds": self.options.deadline}
        settings.update(overrides)
        return BotApi(self.token, record=self.record, **settings)

    def channel(self, card_buttons: ButtonPlacement | None = None) -> TelegramChannel:
        return TelegramChannel(self.api(), card_buttons or self.options.buttons)

    def record(self, event: dict[str, Any]) -> None:
        event = {"at": datetime.now(UTC).isoformat(timespec="seconds"), **event}
        with self.log_path.open("a", encoding="utf-8") as log:
            log.write(json.dumps(event, ensure_ascii=False) + "\n")

    def authorized(self, incoming: Incoming) -> bool:
        sender = incoming.sender
        return bool(sender and sender.private and sender.chat_id == self.chat_id)

    def converse(self, channel: TelegramChannel, conversation: Conversation) -> None:
        """Feed authorized messages and clicks to a conversation until it ends."""
        conversation.start()
        self.wait_for(channel, conversation.handle)

    def wait_for(
        self,
        channel: TelegramChannel,
        handle: Callable[[Incoming], bool],
        any_private_chat: bool = False,
    ) -> Incoming | None:
        """Pass each authorized message or click to `handle` until it says done.

        `any_private_chat` lets the connect step discover an unknown chat.
        """
        end = time.monotonic() + self.options.minutes * 60
        ignored = 0
        while (remaining := end - time.monotonic()) > 0:
            for incoming in channel.receive(wait_seconds=int(min(25, remaining)) or 1):
                if isinstance(incoming, Unsupported):
                    say(f"Unsupported update: {incoming.kind}")
                elif not (any_private_chat or self.authorized(incoming)):
                    ignored += 1
                    say(f"Ignored a message from another chat ({ignored} so far).")
                elif handle(incoming):
                    return incoming
        say(f"No result within {self.options.minutes} min.")
        return None

    def require_chat(self) -> int:
        if self.chat_id is None:
            sys.exit("Set TELEGRAM_CHAT_ID first: run `python probe.py connect`.")
        return self.chat_id


class DryRunApi(BotApi):
    """Prints each request instead of sending it; stops before waiting for users."""

    def __init__(self) -> None:
        super().__init__("dry-run")

    def call(self, method: str, params: dict[str, Any], **_: Any) -> Any:
        if method == "getUpdates":
            if params.get("timeout"):
                sys.exit("Dry run ends here: the next step waits for a user.")
            return []
        request = json.dumps(sanitize(params), ensure_ascii=False, indent=2)
        say(f"--> {method}\n{request}")
        return {"message_id": 0, "chat": {"id": 0}, "username": "dry_run_bot"}


def connect(probe: Probe) -> None:
    """Step 1: reach the bot, discover the private chat and answer it."""
    channel = probe.channel()
    say(f"Connected to @{channel.bot_name()}.")
    channel.skip_waiting()
    say("Now send /start to the bot from your private chat.")

    def first_private_text(incoming: Incoming) -> bool:
        return isinstance(incoming, IncomingText) and bool(
            incoming.sender and incoming.sender.private
        )

    if probe.chat_id is None:
        # Not authorized yet: listen to any private chat once, reply to none.
        found = probe.wait_for(channel, first_private_text, any_private_chat=True)
        if found and found.sender:
            say(
                "A private chat wrote to the bot. If it is yours, authorize it:\n"
                f"  export TELEGRAM_CHAT_ID={found.sender.chat_id}\n"
                "Then run this step again."
            )
        return
    if probe.wait_for(channel, first_private_text):
        channel.send(probe.chat_id, Text("✅ Connected. The probe can reach you."))
        say("Replied in the chat.")


def voice(probe: Probe) -> None:
    """Step 2: receive a voice note completely and send the same audio back."""
    chat_id = probe.require_chat()
    channel = probe.channel()
    channel.skip_waiting()
    channel.send(chat_id, Text("🎙️ Send a short voice note. I will send it back."))

    def echo(incoming: Incoming) -> bool:
        if not isinstance(incoming, IncomingVoice):
            return False
        audio = channel.fetch_voice(incoming)
        SUMMARY.write_bytes(audio)
        seconds = incoming.duration_seconds
        caption = f"🔁 Your voice note: {len(audio)} bytes, {seconds} s"
        channel.send(chat_id, Voice(audio, caption))
        say(f"Saved {len(audio)} bytes to {SUMMARY.name}; the card step plays it.")
        return True

    probe.wait_for(channel, echo)


def card(probe: Probe) -> None:
    """Step 3: send the account card with buttons inside it, then below it."""
    chat_id = probe.require_chat()
    variants: tuple[tuple[ButtonPlacement, str], ...] = (
        ("inside", "Variant A: buttons inside the rich message"),
        ("below", "Variant B: buttons below the message"),
    )
    for placement, title in variants:
        channel = probe.channel(placement)
        channel.send(chat_id, Text(title))
        channel.send(chat_id, account_card(ACCOUNT))
    say("Sent both variants. Compare them on your device; clicks are not handled.")


def interact(probe: Probe) -> None:
    """Step 4: play, correct, then confirm or cancel the account card."""
    chat_id = probe.require_chat()
    channel = probe.channel()
    channel.skip_waiting()
    summary = SUMMARY.read_bytes() if SUMMARY.exists() else None
    probe.converse(
        channel, SajellyReview(channel, chat_id, summary, probe.options.update)
    )


def zorba(probe: Probe) -> None:
    """Step 5: the same mechanics with Zorba's handover content."""
    chat_id = probe.require_chat()
    channel = probe.channel()
    channel.skip_waiting()
    probe.converse(channel, ZorbaHandover(channel, chat_id))


def failure(probe: Probe) -> None:
    """Step 6: a rejection, an unknown acceptance and an unreachable server."""
    chat_id = probe.require_chat()
    cases = (
        ("Empty text: Telegram should reject it.", {}, Text("")),
        (
            "Reply cut off after sending: acceptance should be unknown. "
            "Check the chat: the message may still arrive.",
            {"reply_timeout_seconds": 0.001},
            Text("🧪 Did this arrive although the probe lost the reply?"),
        ),
        (
            f"Unreachable server: retries for {probe.options.deadline} s, "
            "then times out.",
            {"host": UNREACHABLE_HOST},
            Text("🧪 This should never arrive."),
        ),
    )
    for description, overrides, message in cases:
        say(f"\n{description}")
        channel = TelegramChannel(probe.api(**overrides))
        started = time.monotonic()
        try:
            sent = channel.send(chat_id, message)
            say(f"Accepted as message {sent.message_id}.")
        except TelegramFailure as problem:
            elapsed = time.monotonic() - started
            say(f"{type(problem).__name__} after {elapsed:.1f} s: {problem}")


STEPS = {
    "connect": connect,
    "voice": voice,
    "card": card,
    "interact": interact,
    "zorba": zorba,
    "failure": failure,
}


def _token() -> str:
    token = os.environ.get("TELEGRAM_BOT_TOKEN") or getpass.getpass("Bot token: ")
    if not token.strip():
        sys.exit("A bot token is required.")
    return token.strip()


def _chat_id() -> int | None:
    value = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    try:
        return int(value) if value else None
    except ValueError:
        sys.exit("TELEGRAM_CHAT_ID must be a number.")


def say(text: str) -> None:
    print(text, flush=True)


def main() -> None:
    # Arabic card text must print on any console, including Windows.
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("step", choices=STEPS)
    parser.add_argument(
        "--buttons",
        choices=("inside", "below"),
        default="inside",
        help="where card buttons appear (default: inside)",
    )
    parser.add_argument(
        "--update",
        choices=("edit", "new"),
        default="edit",
        help="after a correction, edit the card or send a new one (default: edit)",
    )
    parser.add_argument(
        "--minutes", type=float, default=5, help="how long to wait for you"
    )
    parser.add_argument(
        "--deadline",
        type=float,
        default=30,
        help="seconds each Telegram request may take, retries included",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="print the requests instead of sending them",
    )
    options = parser.parse_args()
    probe = Probe(options)
    try:
        STEPS[options.step](probe)
    except TelegramFailure as problem:
        sys.exit(f"{type(problem).__name__}: {problem}")
    except KeyboardInterrupt:
        sys.exit("Stopped.")
    finally:
        if probe.log_path.exists():
            say(f"Evidence: {probe.log_path.relative_to(HERE)}")


if __name__ == "__main__":
    main()
