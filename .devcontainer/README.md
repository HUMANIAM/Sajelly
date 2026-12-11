# 🐳 Docker-based development

Keep your host machine clean while you contribute to Sajelly.

## 🔬 How it works

Your project files stay on your machine. Docker gives you and your AI agent a
development container with the tools to build, run, and debug Sajelly.

You both work on the same files. Save a change in your editor and the container
sees it immediately. Make a change inside the container and you’ll see it in
your editor too.

## 🛠️ Set up your environment

With Docker running and Docker Compose installed, open a terminal on your
machine in the `Sajelly/` folder. This is also the folder to open in VS Code.
If you use Linux with custom user IDs or
`sudo` for Docker, see the Linux setup note below before the first build.

Build the image and start the container with your project folder mounted:

```sh
docker compose -f .devcontainer/compose.yaml up -d --build
```

Then install the mounted backend in the container’s Python environment:

```sh
docker compose -f .devcontainer/compose.yaml exec backend python -m pip install --no-build-isolation -r requirements-dev.txt
```

From the container’s `backend/` folder, use the commands in the
[project README](../README.md#2-run-the-tests), such as `python -I -m pytest`.
Edits to existing source files are available immediately. Repeat the install
when you add, remove, rename, or replace a linked file.

<details>
<summary>Linux setup for file ownership and sudo</summary>

The container uses user and group IDs of 1000 by default. If yours differ,
set them in each host terminal before running Compose so you own the files
the container writes:

```sh
export HOST_UID="$(id -u)" HOST_GID="$(id -g)"
```

If Docker requires `sudo`, prefix the Compose commands with `sudo`.
For a build with custom IDs, run
`sudo HOST_UID="$(id -u)" HOST_GID="$(id -g)" docker compose -f .devcontainer/compose.yaml up -d --build`.
Rebuild when these IDs, the Dockerfile, or
dependencies in `backend/pyproject.toml` change.

</details>

## ✅ Verify it from your browser

In the same **host terminal**, run this command and leave it running:

```sh
docker compose -f .devcontainer/compose.yaml exec backend python -m uvicorn src.app:app --host 0.0.0.0 --reload
```

`exec backend` runs the command inside the container. It starts the Sajelly
server and reloads it when you edit the source.

When you see `Application startup complete`, open the
[health endpoint](http://127.0.0.1:8000/api/health) in your **host browser**.
You should see `{"status":"ok"}`. That reply comes from Sajelly inside Docker
and confirms your browser can reach it. Press **Ctrl+C** in the terminal to
stop the server.

## ⚙️ Setup details

- [Dockerfile](Dockerfile) defines the Python version and tools included in the development image.
- [compose.yaml](compose.yaml) defines how the container shares your project files and which ports you can reach from your machine.

## 🐛 Report an issue

If a step fails, include the command you ran and the error you saw when you
[open a GitHub issue](https://github.com/HUMANIAM/WebAcademy/issues/new).

Enjoy building Sajelly with Zorba! 🏗️ 👋
