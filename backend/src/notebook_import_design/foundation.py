"""Identity and configuration contracts only; no authentication is implemented.

Requirements: SYS-002, SYS-003 in Sajelly/docs/system_requirements.md#10-access-and-operation--sys
Architecture: Sajelly/backend/docs/architecture/README.md#2-system-boundary
Architecture: Sajelly/backend/docs/architecture/README.md#4-components-and-responsibilities
LLD: Sajelly/ai_assistant/features/notebook-import/design-foundation.md#identity-and-access
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from typing import FrozenSet, Literal, Optional, Protocol, Tuple
from uuid import UUID

Responsibility = Literal["contributor", "reviewer", "administrator"]


@dataclass(frozen=True)
class Settings:
    """Required operator configuration, not loaded or validated here; SYS-003."""

    database_url: str
    private_image_root: Path
    trusted_origin: str
    provider_configuration: Optional[str]
    secure_cookies: bool
    session_lifetime_seconds: int
    login_attempt_limit: int
    login_attempt_window_seconds: int
    allowed_image_media_types: FrozenSet[str]
    max_image_bytes: int
    extraction_timeout_seconds: int
    extraction_lease_seconds: int
    max_extraction_candidates: int
    max_provider_response_bytes: int
    lock_timeout_seconds: int
    ledger_currency: str
    ledger_decimal_places: int
    max_entry_amount: Decimal


@dataclass(frozen=True)
class User:
    """Provisioned identity snapshot; hashes are internal, never API fields; SYS-003."""

    id: UUID
    username: str
    password_hash: str
    enabled: bool


@dataclass(frozen=True)
class UserRoleGrant:
    """Explicit responsibility; administrator is not implicitly reviewer; SYS-003."""

    user_id: UUID
    responsibility: Responsibility


@dataclass(frozen=True)
class AuthSession:
    """Durable session snapshot; raw cookie secrets are not stored; SYS-002/003."""

    id: UUID
    user_id: UUID
    secret_hash: str
    csrf_token_hash: str
    created_at: datetime
    expires_at: datetime
    revoked_at: Optional[datetime]


@dataclass(frozen=True)
class Actor:
    """Current server-resolved authority, never trusted from client roles; SYS-003."""

    user_id: UUID
    responsibilities: FrozenSet[Responsibility]


@dataclass(frozen=True)
class LoginRequest:
    """Input-only credentials; never echo, persist plaintext, or log; SYS-002/003."""

    username: str
    password: str


@dataclass(frozen=True)
class SessionView:
    """Public session view excludes password/hash/cookie secret; SYS-002/003."""

    user_id: UUID
    username: str
    responsibilities: FrozenSet[Responsibility]
    expires_at: datetime
    csrf_token: str


@dataclass(frozen=True)
class AuthenticatedSession:
    """Internal login outcome: cookie secret goes only to cookie transport; SYS-003."""

    session: SessionView
    cookie_secret: str


@dataclass(frozen=True)
class PageQuery:
    """Queue contract: limit defaults to 20, allowed 1–100; no empty cursor."""

    limit: int = 20
    cursor: Optional[str] = None


@dataclass(frozen=True)
class ErrorEnvelope:
    """Safe error contract: no raw values, DB/provider details or secrets; SYS-003."""

    code: str
    message: str
    field: Optional[str]
    retryable: bool


class AuthRepository(Protocol):
    """SQL-only port; no commits or business rules; SYS-002, SYS-003."""

    def find_user(self, username: str) -> Optional[User]: ...

    def find_user_by_id(self, user_id: UUID) -> Optional[User]: ...

    def list_role_grants(self, user_id: UUID) -> Tuple[UserRoleGrant, ...]: ...

    def find_session(self, secret_hash: str) -> Optional[AuthSession]: ...

    def insert_session(self, session: AuthSession) -> AuthSession: ...

    def revoke_session(self, session_id: UUID, revoked_at: datetime) -> None: ...


class AuthService(Protocol):
    """Password/session lifecycle port; all authorization remains unimplemented.

    SYS-002/003. Future login validates trusted origin, password and attempt bounds;
    current_actor rechecks expiry/revocation/enabled status and current role grants.
    A service implementation owns session transactions; repository calls do not.
    """

    def login(self, request: LoginRequest, origin: str) -> AuthenticatedSession: ...

    def current_actor(self, cookie_secret: str) -> Actor: ...

    def get_session(self, cookie_secret: str) -> SessionView: ...

    def logout(
        self, cookie_secret: str, csrf_token: str, origin: str
    ) -> None: ...
