# 🐳 Docker-based development

Keep your host machine clean while you contribute to Sajelly.

## 🔬 How it works

Your project files stay on your machine. Docker gives you and your AI agent a
development container with the tools to build, run, test and debug Sajelly.
Nothing is installed on your host except Docker.

You both work on the same files. Save a change in your editor and the container
sees it immediately. Files the container writes, such as test reports, appear in
your checkout and belong to you.

## 🛠️ Set up your environment

You need Docker with Docker Compose, and a Bash terminal: any terminal on Linux
or macOS, and Git Bash or WSL on Windows. Open it in the `Sajelly/` folder.

```sh
./sajelly-cli setup
```

This builds the image, starts the container with your checkout mounted, and
installs the backend in it. Wait for `Sajelly is ready`. If Docker needs `sudo`,
run `sudo ./sajelly-cli setup`: the files the container writes still belong
to you.

## ⌨️ Everyday commands

You can add `back` to `setup`, `test`, `run` or `debug` to select the backend.
`front` reports that the frontend is still in design. The original `setup dev`
command also works.

| Command | Does |
| --- | --- |
| `./sajelly-cli test` | Runs the tests. After a pull, it first installs your current code and any new dependencies. |
| `./sajelly-cli run` | Starts the backend server and reloads it when you edit the source. |
| `./sajelly-cli debug` | Starts the backend server for a debugger. |
| `./sajelly-cli down` | Removes the container and its image when you're done. Your checkout stays as it is. |

The dev container serves one checkout at a time. Run `./sajelly-cli setup`
from another checkout to switch. The other commands check which checkout the
container serves before using or removing it.

A server started without a terminal, for example by an AI agent, keeps running
after its command stops. `./sajelly-cli down` stops it. `down` keeps Docker's
build cache, which speeds up the next setup; `docker builder prune` frees that
space too, for all your projects.

## ✅ Check it from your browser

Run `./sajelly-cli run` and wait for `Application startup complete`. Open the
[health endpoint](http://127.0.0.1:8000/api/health) in your browser. You should
see `{"status":"ok"}`: that reply comes from Sajelly inside Docker. Press
**Ctrl+C** to stop the server.

## 🐛 Debug

1. Run `./sajelly-cli debug`.
2. In VS Code, open the `Sajelly/` folder, choose **Run and Debug**, and start
   **Attach to Sajelly in Docker** ([launch.json](../.vscode/launch.json)). It
   needs the Python Debugger extension.
3. Set a breakpoint, for example in `backend/src/app.py`, and send a request.

The debug server doesn't reload on edits. Press **Ctrl+C** and start it again.

## 🌱 Git stays on your host

The container mounts only `Sajelly/`, while the repository's `.git` folder is
one level up. Commit, pull and push in a terminal on your host.

## 🧰 In a Dev Containers window

You can also open `Sajelly/` in VS Code and run **Dev Containers: Reopen in
Container**. VS Code then works inside the same container. In its terminal, run
the commands from `/workspaces/Sajelly/backend`:

```sh
python -m pip install -r requirements-dev.txt          # after a pull
python -I -m pytest                                    # the tests
python -m uvicorn src.app:app --host 0.0.0.0 --reload  # the server
```

Use Git from a host terminal, as above.

## ⚙️ Setup details

- [Dockerfile](Dockerfile) defines the Python version and the tools in the image.
- [compose.yaml](compose.yaml) defines how the container shares your project
  files and which ports you can reach from your machine: 8000 for the server and
  5678 for the debugger, on `127.0.0.1` only.
- On Linux, `setup` builds the image with your user and group IDs. To choose
  others, set `HOST_UID` and `HOST_GID` before running it.

## 🙋 Report an issue

If a step fails, include the command you ran and the error you saw when you
[open a GitHub issue](https://github.com/HUMANIAM/WebAcademy/issues/new).

Enjoy building Sajelly with Zorba! 🏗️ 👋
