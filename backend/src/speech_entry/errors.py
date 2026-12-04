"""The shape every speech-entry failure shares, whichever layer raises it.

Each layer defines its own failures beside the rule that raises them, as
subclasses of SajellyError: a stable code, the values that explain the failure,
and a message per language. The transport answers every one of them the same
way, so no failure needs to know about HTTP.
"""

from collections.abc import Mapping
from typing import ClassVar

# A value a failure's explanation uses; JSON scalars, so a client can read it.
ContextValue = int | float | str

# The language failures are explained in when a request names no supported one.
DEFAULT_LANGUAGE = "ar-EG"


class SajellyError(Exception):
    """A failure with a stable code, the values that explain it, and its messages.

    A subclass is a dataclass whose fields are those values. Its messages are
    templates, one per language, that name the fields they use.

    Attributes:
        code: What failed, as a stable code the client maps to its own words.
        messages: A message template for each supported language, keyed by its
            BCP 47 tag.
    """

    code: ClassVar[str]
    messages: ClassVar[Mapping[str, str]]

    @property
    def context(self) -> dict[str, ContextValue]:
        """The values that explain the failure: the subclass's fields."""
        raise NotImplementedError

    def describe(self, language: str) -> str:
        """Explain the failure to the user.

        Args:
            language: The language to explain it in; DEFAULT_LANGUAGE when the
                failure has no message in it.

        Returns:
            The message for that language, filled in with the context, its
            numbers written as the language writes them.
        """
        raise NotImplementedError


# The earlier design's failures; each leaves with the capability that replaces it.
class ProposalNotFound(Exception):
    """No proposal with that id is in the store."""


class StaleRevision(Exception):
    """The revision given is not the proposal's current revision."""


class AudioModelNotConfigured(Exception):
    """The real audio model is selected, but no API key is set.

    The server refuses to start: a misconfigured deployment is an operational
    failure, never an answer to a request.
    """
