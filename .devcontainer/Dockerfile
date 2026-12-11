FROM python:3.11-slim-bookworm

ENV PIP_NO_CACHE_DIR=1 \
    PYTHONDONTWRITEBYTECODE=1

# Only dependency metadata enters the build context.
COPY backend/pyproject.toml /tmp/pyproject.toml
RUN python -c 'import subprocess, sys, tomllib; \
    data = tomllib.load(open("/tmp/pyproject.toml", "rb")); \
    project = data["project"]; \
    subprocess.run([sys.executable, "-m", "pip", "install", \
        *data["build-system"]["requires"], *project["dependencies"], \
        *project["optional-dependencies"]["test"], "debugpy"], check=True)' \
    && rm /tmp/pyproject.toml

ARG HOST_UID=1000
ARG HOST_GID=1000
RUN groupadd --non-unique --gid "$HOST_GID" vscode \
    && useradd --no-log-init --create-home --uid "$HOST_UID" --gid vscode --shell /bin/bash vscode

USER vscode

# Install the editable checkout here during setup, reusing the image's dependencies.
RUN python -m venv --system-site-packages /home/vscode/.venv
ENV PATH="/home/vscode/.venv/bin:${PATH}"
