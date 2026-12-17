"""Telegram Bot API transport: one HTTPS request per method call.

This module is the only place that knows Telegram's wire format, host and
token. It classifies every outcome the way TG-003 describes: Telegram accepted
the request, rejected it, could not be reached in time, or may have accepted a
message whose reply was lost. It never repeats a request that could deliver a
message twice.

Reference: https://core.telegram.org/bots/api#making-requests (Bot API 10.5).
"""

import http.client
import json
import ssl
import time
import uuid
from collections.abc import Callable
from typing import Any

API_HOST = "api.telegram.org"

# Keys whose values identify a person or chat. Evidence logs keep their shape,
# not their value.
_PRIVATE_KEYS = frozenset(
    {
        "chat_id",
        "chat_instance",
        "first_name",
        "last_name",
        "username",
        "phone_number",
    }
)
_PRIVATE_OWNERS = frozenset({"chat", "from", "user", "sender_chat"})
_MAX_BACKOFF_SECONDS = 8.0

UploadedFile = tuple[str, bytes, str]  # (file name, content, MIME type)


class TelegramFailure(Exception):
    """The request did not produce a result. The client decides what to do."""


class Rejected(TelegramFailure):
    """Telegram refused the request. Repeating it unchanged will not help."""

    def __init__(self, error_code: int | None, description: str) -> None:
        super().__init__(f"Telegram rejected the request ({error_code}): {description}")
        self.error_code = error_code
        self.description = description


class TimedOut(TelegramFailure):
    """No result within the deadline. Telegram did not accept the request."""


class UnknownAcceptance(TelegramFailure):
    """The request reached Telegram, but its reply was lost or unreadable.

    Telegram may have accepted it. It is not resent automatically.
    """


class UnusableReply(TelegramFailure):
    """Telegram replied with something that holds no usable result."""


class _NotSent(Exception):
    """The connection failed before any request bytes left this machine."""


class _NoReply(Exception):
    """The request may have been sent, but no complete reply arrived."""


class BotApi:
    """Calls Bot API methods within a finite deadline.

    `repeatable` marks a call that is safe to send again after it may have
    reached Telegram, such as reading updates. Calls that send or change a
    message are not repeatable.
    """

    def __init__(
        self,
        token: str,
        *,
        deadline_seconds: float = 30.0,
        host: str = API_HOST,
        reply_timeout_seconds: float | None = None,
        record: Callable[[dict[str, Any]], None] | None = None,
    ) -> None:
        self._token = token
        self._deadline_seconds = deadline_seconds
        self._host = host
        self._reply_timeout_seconds = reply_timeout_seconds
        self._record = record or (lambda event: None)
        self._tls = ssl.create_default_context()

    def call(
        self,
        method: str,
        params: dict[str, Any],
        *,
        repeatable: bool,
        files: dict[str, UploadedFile] | None = None,
        wait_seconds: float = 0.0,
    ) -> Any:
        """Call `method` and return its `result`, or raise a TelegramFailure.

        `wait_seconds` extends the deadline for long polling, where Telegram
        holds the request open until an update arrives.
        """
        body, content_type = _encode(params, files)
        event: dict[str, Any] = {"method": method, "request": _describe(params, files)}
        try:
            result = self._call(
                method, body, content_type, repeatable=repeatable, wait=wait_seconds
            )
        except TelegramFailure as failure:
            event["failure"] = type(failure).__name__
            event["reason"] = str(failure)
            self._record(event)
            raise
        event["result"] = sanitize(result)
        self._record(event)
        return result

    def download(self, file_path: str, expected_size: int | None) -> bytes:
        """Download a file that getFile prepared, rejecting incomplete content."""
        path = f"/file/bot{self._token}/{file_path}"
        deadline = time.monotonic() + self._deadline_seconds
        status, content = self._repeat_until_reply(path, None, "", deadline, True)
        event: dict[str, Any] = {"method": "download", "status": status}
        if status != 200:
            event["failure"] = "Rejected"
            self._record(event)
            raise Rejected(status, "file download refused")
        if expected_size is not None and len(content) != expected_size:
            event["failure"] = "UnusableReply"
            self._record(event)
            raise UnusableReply(
                f"downloaded {len(content)} of {expected_size} bytes; "
                "incomplete audio is not passed on"
            )
        event["bytes"] = len(content)
        self._record(event)
        return content

    def _call(
        self,
        method: str,
        body: bytes,
        content_type: str,
        *,
        repeatable: bool,
        wait: float,
    ) -> Any:
        path = f"/bot{self._token}/{method}"
        deadline = time.monotonic() + self._deadline_seconds + wait
        while True:
            status, content = self._repeat_until_reply(
                path, body, content_type, deadline, repeatable
            )
            reply = _parse(content)
            if reply is None:
                if status >= 500 and repeatable:
                    _pause(1.0, deadline)
                    continue
                if repeatable:
                    raise UnusableReply(f"HTTP {status} without a Bot API reply")
                raise UnknownAcceptance(
                    f"HTTP {status} without a Bot API reply; "
                    "Telegram may have accepted the request"
                )
            if reply["ok"]:
                if "result" not in reply:
                    raise _unusable(repeatable, "reply has no result")
                return reply["result"]
            parameters = reply.get("parameters") or {}
            retry_after = parameters.get("retry_after")
            if isinstance(retry_after, int):
                if time.monotonic() + retry_after > deadline:
                    raise TimedOut(
                        f"Telegram asked to wait {retry_after} s, "
                        "which exceeds the remaining time"
                    )
                time.sleep(retry_after)
                continue
            error_code = reply.get("error_code")
            if isinstance(error_code, int) and error_code >= 500:
                if repeatable:
                    _pause(1.0, deadline)
                    continue
                raise UnknownAcceptance(
                    f"Telegram server error {error_code}; "
                    "it may have accepted the request"
                )
            raise Rejected(error_code, str(reply.get("description", "")))

    def _repeat_until_reply(
        self,
        path: str,
        body: bytes | None,
        content_type: str,
        deadline: float,
        repeatable: bool,
    ) -> tuple[int, bytes]:
        """Exchange one request, retrying only when that cannot duplicate it."""
        backoff = 1.0
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimedOut("Telegram could not be reached before the deadline")
            try:
                return self._exchange(path, body, content_type, remaining)
            except _NotSent:
                pass
            except _NoReply as no_reply:
                if not repeatable:
                    raise UnknownAcceptance(
                        f"no reply after sending ({no_reply}); "
                        "Telegram may have accepted the request"
                    ) from None
            _pause(backoff, deadline)
            backoff = min(backoff * 2, _MAX_BACKOFF_SECONDS)

    def _exchange(
        self, path: str, body: bytes | None, content_type: str, timeout: float
    ) -> tuple[int, bytes]:
        # Connecting first separates "never sent" from "sent, reply lost".
        # Errors name only their type: the request path contains the token.
        connection = http.client.HTTPSConnection(
            self._host, timeout=timeout, context=self._tls
        )
        try:
            try:
                connection.connect()
            except OSError as error:
                raise _NotSent(type(error).__name__) from None
            if self._reply_timeout_seconds is not None and connection.sock:
                connection.sock.settimeout(self._reply_timeout_seconds)
            headers = {"Content-Type": content_type} if body is not None else {}
            try:
                connection.request(
                    "POST" if body is not None else "GET",
                    path,
                    body=body,
                    headers=headers,
                )
                response = connection.getresponse()
                return response.status, response.read()
            except (OSError, http.client.HTTPException) as error:
                raise _NoReply(type(error).__name__) from None
        finally:
            connection.close()


def sanitize(value: Any, owner: str | None = None) -> Any:
    """Copy a Bot API value without the data that identifies people or chats."""
    if isinstance(value, dict):
        cleaned: dict[str, Any] = {}
        for key, item in value.items():
            private = key in _PRIVATE_KEYS or (key == "id" and owner in _PRIVATE_OWNERS)
            cleaned[key] = f"<{key}>" if private else sanitize(item, key)
        return cleaned
    if isinstance(value, list):
        return [sanitize(item, owner) for item in value]
    return value


def _encode(
    params: dict[str, Any], files: dict[str, UploadedFile] | None
) -> tuple[bytes, str]:
    if not files:
        body = json.dumps(params, ensure_ascii=False).encode("utf-8")
        return body, "application/json"
    # Uploads need multipart/form-data; nested values travel as JSON text.
    boundary = uuid.uuid4().hex
    parts: list[bytes] = []
    for name, value in params.items():
        text = (
            value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
        )
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n'
            f"{text}\r\n".encode()
        )
    for name, (file_name, content, mime_type) in files.items():
        parts.append(
            f"--{boundary}\r\nContent-Disposition: form-data; "
            f'name="{name}"; filename="{file_name}"\r\n'
            f"Content-Type: {mime_type}\r\n\r\n".encode()
            + content
            + b"\r\n"
        )
    parts.append(f"--{boundary}--\r\n".encode())
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


def _describe(
    params: dict[str, Any], files: dict[str, UploadedFile] | None
) -> dict[str, Any]:
    described = sanitize(params)
    for name, (file_name, content, _) in (files or {}).items():
        described[name] = f"<{file_name}: {len(content)} bytes>"
    return described


def _parse(content: bytes) -> dict[str, Any] | None:
    try:
        reply = json.loads(content)
    except ValueError:
        return None
    if not isinstance(reply, dict) or not isinstance(reply.get("ok"), bool):
        return None
    return reply


def _unusable(repeatable: bool, reason: str) -> TelegramFailure:
    if repeatable:
        return UnusableReply(reason)
    return UnknownAcceptance(f"{reason}; Telegram may have accepted the request")


def _pause(seconds: float, deadline: float) -> None:
    time.sleep(max(0.0, min(seconds, deadline - time.monotonic())))
