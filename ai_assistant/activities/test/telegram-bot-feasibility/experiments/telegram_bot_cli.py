"""Talk to Sajelly through Telegram, with scripted answers.

    python telegram_bot_cli.py --entry <folder> [--telegram_key <key>]

The entry folder holds the two scripted recordings: summary.ogg, played with
the first card, and correction.ogg, played with the corrected card. Everything
you send is saved in <folder>/received/, together with a log of every Bot API
call without names or chat and user IDs. The first private chat that writes
to the bot is the only one served until you stop with Ctrl+C.
"""

import argparse
import getpass
import io
import json
import os
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from channel import (
    Click,
    Incoming,
    IncomingText,
    IncomingVoice,
    TelegramChannel,
    Unsupported,
)
from sajelly import SajellyReview
from telegram_api import BotApi, Rejected, TelegramFailure

SCRIPTED = ("summary.ogg", "correction.ogg")
WAIT_SECONDS = 25
# Telegram's answers to getUpdates that waiting cannot fix: a wrong key (401,
# 404) or another copy of this bot already receiving updates (409).
FATAL = frozenset({401, 404, 409})
Recordings = tuple[bytes, bytes]


class Received:
    """Keeps what the user sent, and the evidence log, in the entry folder."""

    def __init__(self, entry: Path) -> None:
        self.folder = entry / "received"
        self.folder.mkdir(exist_ok=True)
        self._log = self.folder / f"telegram-{_stamp()}.jsonl"

    def record(self, event: dict[str, Any]) -> None:
        event = {"at": datetime.now(UTC).isoformat(timespec="seconds"), **event}
        with self._log.open("a", encoding="utf-8") as log:
            log.write(json.dumps(event, ensure_ascii=False) + "\n")

    def save(self, name: str, content: bytes) -> Path:
        path = self.folder / f"{_stamp()}-{name}"
        path.write_bytes(content)
        return path


def serve(channel: TelegramChannel, received: Received, scripted: Recordings) -> None:
    say(f"Connected to @{channel.bot_name()}.")
    skipped = channel.skip_waiting()
    if skipped:
        say(f"Skipped {skipped} message(s) sent before the start.")
    say("Speak or write to the bot in Telegram. Ctrl+C stops.")
    chat_id: int | None = None
    review: SajellyReview | None = None
    while True:
        try:
            for incoming in channel.receive(WAIT_SECONDS):
                sender = incoming.sender
                if isinstance(incoming, Unsupported) or not sender:
                    say(f"Not handled: {_kind(incoming)}.")
                    continue
                if not sender.private or sender.chat_id is None:
                    say("Ignored a message from a group or an unknown chat.")
                    continue
                if review is None:
                    chat_id = sender.chat_id
                    review = SajellyReview(channel, chat_id, *scripted)
                    say("Serving the first private chat that wrote to the bot.")
                elif sender.chat_id != chat_id:
                    say("Ignored a message from another chat.")
                    continue
                _keep(channel, received, incoming)
                review.handle(incoming)
        except TelegramFailure as failure:
            if isinstance(failure, Rejected) and failure.error_code in FATAL:
                sys.exit(f"Stopped: {failure}")
            # The client decides: report it and keep listening.
            say(f"{type(failure).__name__}: {failure}")


def _keep(channel: TelegramChannel, received: Received, incoming: Incoming) -> None:
    if isinstance(incoming, IncomingVoice):
        path = received.save("voice.ogg", channel.fetch_voice(incoming))
        say(f"Voice saved: {path.name}")
    elif isinstance(incoming, IncomingText):
        path = received.save("text.txt", incoming.text.encode("utf-8"))
        say(f"Text saved: {path.name}")
    elif isinstance(incoming, Click):
        say(f"Click: {incoming.action}")


def _kind(incoming: Incoming) -> str:
    if isinstance(incoming, Unsupported):
        return incoming.kind
    return type(incoming).__name__


def _scripted(entry: Path) -> Recordings:
    missing = [name for name in SCRIPTED if not (entry / name).is_file()]
    if missing:
        sys.exit(f"The entry folder needs {' and '.join(missing)}.")
    summary, correction = ((entry / name).read_bytes() for name in SCRIPTED)
    return summary, correction


def _token(key: str | None) -> str:
    # Prefer the environment: a key on the command line stays in shell history.
    token = key or os.environ.get("TELEGRAM_BOT_TOKEN") or getpass.getpass("Key: ")
    if not token.strip():
        sys.exit("A Telegram bot key is required.")
    return token.strip()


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
        help="folder with summary.ogg and correction.ogg",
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
    scripted = _scripted(options.entry)
    received = Received(options.entry)
    api = BotApi(
        _token(options.telegram_key),
        deadline_seconds=options.deadline,
        record=received.record,
    )
    try:
        serve(TelegramChannel(api), received, scripted)
    except KeyboardInterrupt:
        say(f"Stopped. Your messages and the log are in {received.folder}.")


if __name__ == "__main__":
    main()
