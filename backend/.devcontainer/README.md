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
machine in `Sajelly/backend`. If you use Linux with custom user IDs or
`sudo` for Docker, see the Linux setup note below before the first build.

```sh
docker compose -f .devcontainer/compose.yaml up -d --build
```

`-f` selects the Compose file. `--build` prepares the image, and `up -d`
starts the backend container in the background. The first build may take a few
minutes. When it finishes, your prompt returns and the container is ready for
commands.

<details>
<summary>Linux setup for file ownership and sudo</summary>

The container uses user and group IDs of 1000 by default. If yours differ,
set them in each host terminal before running Compose so you own the files
the container writes:

```sh
export HOST_UID="$(id -u)" HOST_GID="$(id -g)"
```

If Docker requires `sudo`, prefix the Compose commands with `sudo`. For a
build with custom IDs, use `sudo HOST_UID="$(id -u)" HOST_GID="$(id -g)" docker compose`
followed by the same arguments. Rebuild when these IDs, the Dockerfile, or
dependencies in `pyproject.toml` change.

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

For setup details, see the [Compose configuration](compose.yaml) and
[Dockerfile](Dockerfile). If a step fails, include the command you ran, the
error you saw, and any relevant terminal output in a
[GitHub issue](https://github.com/HUMANIAM/WebAcademy/issues/new).

Enjoy building Sajelly with Zorba! 🏗️ 👋
