FROM python:3.11-slim-bookworm

ENV PIP_NO_CACHE_DIR=1 \
    PYTHONDONTWRITEBYTECODE=1

ARG HOST_UID=1000
ARG HOST_GID=1000
ARG USERNAME=sajelly
ENV HOME=/workspaces

# Match the host UID and GID so you own files created in the mounted project.
RUN groupadd --non-unique --gid "$HOST_GID" "$USERNAME" \
    && useradd --no-log-init --create-home --home-dir "$HOME" \
        --uid "$HOST_UID" --gid "$USERNAME" --shell /bin/bash "$USERNAME"

USER ${USERNAME}

# Install project dependencies after mounting the checkout.
ENV VIRTUAL_ENV="${HOME}/.venv"
RUN python -m venv "$VIRTUAL_ENV"
ENV PATH="${VIRTUAL_ENV}/bin:${PATH}"

WORKDIR ${HOME}/Sajelly/backend

# Keep the environment available between development commands.
CMD ["sleep", "infinity"]
