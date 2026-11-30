"""What the user is told, in Egyptian Arabic, when a request fails."""


def failure_message(error: Exception) -> str:
    """Explain a failure to the user in plain Egyptian Arabic.

    Args:
        error: The failure raised while handling the request.

    Returns:
        A short message saying what went wrong and what to do next, filled in
        with the context the error carries, such as the recording's length.
    """
    raise NotImplementedError
