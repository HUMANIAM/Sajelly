"""Talk to Sajelly through Telegram, with scripted answers.

    python telegram_bot_cli.py --entry <folder> [--telegram_key <key>]

The bot key comes from --telegram_key, TELEGRAM_BOT_TOKEN or a hidden prompt.
With TELEGRAM_CHAT_ID set, the bot greets that chat as soon as it starts;
without it, the first private chat that writes to the bot is served.

The entry folder holds two scripted recordings: summary.ogg, played with the
first card, and correction.ogg, played with the corrected card. When one is
missing, the bot asks you to record it. Everything you send is saved in
<folder>/received/, with a log of every Bot API call without names or IDs.
"""

import argparse
import getpass
import io
import json
import os
import sys
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from channel import (
    Click,
    Incoming,
    IncomingText,
    IncomingVoice,
    TelegramChannel,
    Text,
    Unsupported,
)
from sajelly import SajellyReview
from telegram_api import BotApi, Rejected, TelegramFailure

WAIT_SECONDS = 25
# Telegram's answers to getUpdates that waiting cannot fix: a wrong key (401,
# 404) or another copy of this bot already receiving updates (409).
FATAL = frozenset({401, 404, 409})
RECORDINGS = (
    ("summary.ogg", "🎙️ Record the summary Sajelly plays with the first card."),
    ("correction.ogg", "🎙️ Record the reply Sajelly plays after a correction."),
)
READY = "👋 Zorba is ready. Speak or write a customer entry."


class Received:
    """Keeps what the user sent, and the evidence log, in the entry folder."""

    def __init__(self, entry: Path) -> None:
        self.folder = entry / "received"
        self.folder.mkdir(parents=True, exist_ok=True)
        self._log = self.folder / f"telegram-{_stamp()}.jsonl"

    def record(self, event: dict[str, Any]) -> None:
        event = {"at": datetime.now(UTC).isoformat(timespec="seconds"), **event}
        with self._log.open("a", encoding="utf-8") as log:
            log.write(json.dumps(event, ensure_ascii=False) + "\n")

    def save(self, name: str, content: bytes) -> Path:
        path = self.folder / f"{_stamp()}-{name}"
        path.write_bytes(content)
        return path


def serve(
    channel: TelegramChannel, entry: Path, received: Received, chat_id: int | None
) -> None:
    bot = channel.bot_name()
    say(f"Connected to @{bot}.")
    channel.skip_waiting()
    if chat_id is None:
        say(f"Open https://t.me/{bot} on your phone and press Start.")
        chat_id = _first_private_chat(channel)
        say(
            "Found your chat. To be greeted at every start, set:\n"
            f"  TELEGRAM_CHAT_ID={chat_id}"
        )
    messages = _from_chat(channel, chat_id)
    channel.send(chat_id, Text("👋 Zorba is connected."))
    summary, correction = (
        _recording(channel, chat_id, entry / name, request, messages)
        for name, request in RECORDINGS
    )
    review = SajellyReview(channel, chat_id, summary, correction)
    channel.send(chat_id, Text(READY))
    say("Ready. Talk to the bot in Telegram. Ctrl+C stops.")
    for incoming in messages:
        try:
            _keep(channel, received, incoming)
            review.handle(incoming)
        except TelegramFailure as failure:
            # The client decides: report it and keep listening.
            say(f"{type(failure).__name__}: {failure}")


def _first_private_chat(channel: TelegramChannel) -> int:
    for incoming in _from_chat(channel, None):
        if incoming.sender and incoming.sender.chat_id is not None:
            return incoming.sender.chat_id
    raise AssertionError("unreachable: the message stream never ends")


def _from_chat(channel: TelegramChannel, chat_id: int | None) -> Iterator[Incoming]:
    """Yield messages and clicks from one private chat, or any if `chat_id` is None."""
    while True:
        try:
            batch = channel.receive(WAIT_SECONDS)
        except TelegramFailure as failure:
            if isinstance(failure, Rejected) and failure.error_code in FATAL:
                sys.exit(f"Stopped: {failure}")
            say(f"{type(failure).__name__}: {failure}")
            continue
        for incoming in batch:
            sender = incoming.sender
            if isinstance(incoming, Unsupported):
                say(f"Not handled: {incoming.kind}.")
            elif not sender or not sender.private or sender.chat_id is None:
                say("Ignored a message from a group or an unknown chat.")
            elif chat_id is not None and sender.chat_id != chat_id:
                say("Ignored a message from another chat.")
            else:
                yield incoming


def _recording(
    channel: TelegramChannel,
    chat_id: int,
    path: Path,
    request: str,
    messages: Iterator[Incoming],
) -> bytes:
    """Return a scripted recording, asking the user to record it when missing."""
    if path.is_file():
        return path.read_bytes()
    channel.send(chat_id, Text(request))
    say(f"Waiting for {path.name} in Telegram.")
    for incoming in messages:
        if isinstance(incoming, IncomingVoice):
            audio = channel.fetch_voice(incoming)
            path.write_bytes(audio)
            channel.send(chat_id, Text(f"✅ Saved as {path.name}."))
            say(f"Saved {path}.")
            return audio
        if isinstance(incoming, Click):
            channel.acknowledge(incoming)
        channel.send(chat_id, Text("🎙️ Please send a voice note."))
    raise AssertionError("unreachable: the message stream never ends")


def _keep(channel: TelegramChannel, received: Received, incoming: Incoming) -> None:
    if isinstance(incoming, IncomingVoice):
        path = received.save("voice.ogg", channel.fetch_voice(incoming))
        say(f"Voice saved: {path.name}")
    elif isinstance(incoming, IncomingText):
        path = received.save("text.txt", incoming.text.encode("utf-8"))
        say(f"Text saved: {path.name}")
    elif isinstance(incoming, Click):
        say(f"Click: {incoming.action}")


def _token(key: str | None) -> str:
    # Prefer the environment: a key on the command line stays in shell history.
    token = key or os.environ.get("TELEGRAM_BOT_TOKEN") or getpass.getpass("Key: ")
    if not token.strip():
        sys.exit("A Telegram bot key is required.")
    return token.strip()


def _chat_id() -> int | None:
    value = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not value:
        return None
    if not value.lstrip("-").isdigit():
        sys.exit("TELEGRAM_CHAT_ID must be the number the CLI printed.")
    return int(value)


def _stamp() -> str:
    return datetime.now(UTC).strftime("%Y%m%dT%H%M%S%fZ")


def say(text: str) -> None:
    print(text, flush=True)


def main() -> None:
    # Arabic text must print on any console, including Windows.
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--entry",
        type=Path,
        required=True,
        help="folder for summary.ogg, correction.ogg and what you send",
    )
    parser.add_argument(
        "--telegram_key",
        help="bot key; defaults to TELEGRAM_BOT_TOKEN or a hidden prompt",
    )
    parser.add_argument(
        "--deadline",
        type=float,
        default=30,
        help="seconds each Telegram request may take, retries included",
    )
    options = parser.parse_args()
    chat_id = _chat_id()
    received = Received(options.entry)
    api = BotApi(
        _token(options.telegram_key),
        deadline_seconds=options.deadline,
        record=received.record,
    )
    try:
        serve(TelegramChannel(api), options.entry, received, chat_id)
    except TelegramFailure as failure:
        sys.exit(f"Stopped: {type(failure).__name__}: {failure}")
    except KeyboardInterrupt:
        say(f"Stopped. Your messages and the log are in {received.folder}.")


if __name__ == "__main__":
    main()
