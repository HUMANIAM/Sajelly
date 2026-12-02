"""Keeps the voice interaction sessions for the voice interaction service.

Sessions live in an in-memory SQLite database of the store's own: nothing
survives the process. The store offers only what the service needs.
"""

from collections import OrderedDict
from sqlite3 import Connection
from typing import Any, ClassVar

from sqlalchemy import event, func
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, SQLModel, col, create_engine, select

from src.speech_entry.voice_interaction_model import (
    TurnAnswer,
    VoiceInteraction,
    VoiceTurn,
    utc_now,
)


class VoiceInteractionNotFound(Exception):
    """No session with that id is in the store."""

    code: ClassVar[str] = "voice_interaction_not_found"

    @property
    def context(self) -> dict[str, int | float]:
        """The details a client needs to explain the failure; none here."""
        return {}

    def describe(self, language: str) -> str:
        """Explain the failure to the user.

        Args:
            language: A supported language, such as "ar-EG".

        Returns:
            That the draft is gone, and to start a new recording.
        """
        raise NotImplementedError


class StaleRevision(Exception):
    """The revision given is not the session's latest revision."""

    code: ClassVar[str] = "stale_revision"

    @property
    def context(self) -> dict[str, int | float]:
        """The details a client needs to explain the failure; none here."""
        return {}

    def describe(self, language: str) -> str:
        """Explain the failure to the user.

        Args:
            language: A supported language, such as "ar-EG".

        Returns:
            That a newer version of the draft exists, and to start a new
            recording.
        """
        raise NotImplementedError


class CorrectionCancelled(Exception):
    """The correction was cancelled, so its turn is not kept."""

    code: ClassVar[str] = "correction_cancelled"

    @property
    def context(self) -> dict[str, int | float]:
        """The details a client needs to explain the failure; none here."""
        return {}

    def describe(self, language: str) -> str:
        """Explain the failure to the user.

        Args:
            language: A supported language, such as "ar-EG".

        Returns:
            That the correction was cancelled and its recording deleted.
        """
        raise NotImplementedError


def _enforce_foreign_keys(connection: Connection, _record: Any) -> None:
    connection.execute("PRAGMA foreign_keys=ON")


class VoiceInteractionStore:
    """Keeps a bounded number of voice interaction sessions in memory.

    Every turn is its session's next revision. When a session beyond the
    capacity starts, the one updated longest ago leaves. A correction is named
    by its session and the revision it was made against; a cancelled one
    leaves no turn. No method awaits, so each check and the write that follows
    it are atomic within one event loop.
    """

    def __init__(self, capacity: int = 100) -> None:
        """Create an empty store, in a new in-memory database.

        Args:
            capacity: The most sessions, and cancelled corrections, kept at once.
        """
        self._capacity = capacity
        self._cancelled: OrderedDict[tuple[str, int], None] = OrderedDict()
        self._engine = create_engine(
            "sqlite://",
            poolclass=StaticPool,
            connect_args={"check_same_thread": False},
        )
        event.listen(self._engine, "connect", _enforce_foreign_keys)
        tables = SQLModel.metadata.tables
        SQLModel.metadata.create_all(
            self._engine, tables=[tables["voice_interaction"], tables["voice_turn"]]
        )

    def open(
        self, currency: str, language: str, client_audio: bytes, answer: TurnAnswer
    ) -> VoiceTurn:
        """Start a session with its first turn, at revision 1.

        Args:
            currency: The ISO 4217 code of the sale's amounts, for the session.
            language: The BCP 47 tag the recording is spoken in.
            client_audio: The recording as the client sent it.
            answer: The audio model's answer to the recording.

        Returns:
            The first turn; its interaction_id names the new session.
        """
        with Session(self._engine, expire_on_commit=False) as session:
            self._make_room(session)
            interaction = VoiceInteraction(currency=currency)
            turn = VoiceTurn(
                interaction_id=interaction.id,
                revision=1,
                language=language,
                client_audio=client_audio,
                model_reply=answer.model_dump(mode="json"),
            )
            session.add(interaction)
            session.add(turn)
            session.commit()
            return turn

    def add_turn(
        self,
        interaction_id: str,
        revision: int,
        language: str,
        client_audio: bytes,
        answer: TurnAnswer,
    ) -> VoiceTurn:
        """Add a turn to a session, as its next revision.

        Args:
            interaction_id: The session.
            revision: The session's latest revision, as the user last saw it.
            language: The BCP 47 tag the recording is spoken in.
            client_audio: The recording as the client sent it.
            answer: The audio model's answer to the recording.

        Returns:
            The new turn, at the next revision.

        Raises:
            VoiceInteractionNotFound: If the session is not in the store.
            StaleRevision: If revision is not the session's latest revision.
            CorrectionCancelled: If this correction was cancelled; nothing is kept.
        """
        if (interaction_id, revision) in self._cancelled:
            raise CorrectionCancelled
        with Session(self._engine, expire_on_commit=False) as session:
            latest = self._latest_turn(session, interaction_id, revision)
            interaction = session.get(VoiceInteraction, interaction_id)
            if interaction is None:
                raise VoiceInteractionNotFound
            interaction.updated_at = utc_now()
            turn = VoiceTurn(
                interaction_id=interaction_id,
                revision=latest.revision + 1,
                language=language,
                client_audio=client_audio,
                model_reply=answer.model_dump(mode="json"),
            )
            session.add(interaction)
            session.add(turn)
            session.commit()
            return turn

    def get(self, interaction_id: str, revision: int) -> VoiceTurn:
        """Find a session's latest turn, which holds the draft under review.

        Args:
            interaction_id: The session.
            revision: The session's latest revision, as the user last saw it.

        Returns:
            The latest turn; its answer holds the draft and the model's reply.

        Raises:
            VoiceInteractionNotFound: If the session is not in the store.
            StaleRevision: If revision is not the session's latest revision.
        """
        with Session(self._engine, expire_on_commit=False) as session:
            return self._latest_turn(session, interaction_id, revision)

    def cancel_correction(self, interaction_id: str, revision: int) -> None:
        """Make sure a correction leaves no turn.

        The correction is the one made against revision. A turn it adds later
        is refused; if its turn is already the session's latest, it is removed.
        Cancelling an unknown correction, or twice, is safe.

        Args:
            interaction_id: The session.
            revision: The revision the correction was made against.
        """
        key = (interaction_id, revision)
        self._cancelled[key] = None
        self._cancelled.move_to_end(key)
        while len(self._cancelled) > self._capacity:
            self._cancelled.popitem(last=False)
        with Session(self._engine) as session:
            latest = self._find_latest(session, interaction_id)
            if latest is None or latest.revision != revision + 1:
                return
            session.delete(latest)
            session.commit()

    def _find_latest(self, session: Session, interaction_id: str) -> VoiceTurn | None:
        statement = (
            select(VoiceTurn)
            .where(VoiceTurn.interaction_id == interaction_id)
            .order_by(col(VoiceTurn.revision).desc())
        )
        return session.exec(statement).first()

    def _latest_turn(
        self, session: Session, interaction_id: str, revision: int
    ) -> VoiceTurn:
        latest = self._find_latest(session, interaction_id)
        if latest is None:
            raise VoiceInteractionNotFound
        if latest.revision != revision:
            raise StaleRevision
        return latest

    def _make_room(self, session: Session) -> None:
        count = session.exec(select(func.count()).select_from(VoiceInteraction)).one()
        if count < self._capacity:
            return
        oldest = session.exec(
            select(VoiceInteraction).order_by(col(VoiceInteraction.updated_at))
        ).first()
        if oldest is None:
            return
        turns = session.exec(
            select(VoiceTurn).where(VoiceTurn.interaction_id == oldest.id)
        ).all()
        for turn in turns:
            session.delete(turn)
        session.delete(oldest)
        session.flush()
