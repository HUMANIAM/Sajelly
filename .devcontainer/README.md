# 🐳 Development environment

We want you to focus on building Sajelly, not configuring your computer.

Docker provides an isolated development environment for you and your AI agent.
It contains the tools and dependencies needed to build, run, test and debug
Sajelly.

Your project files stay on your computer. You can edit them using your preferred
tools, while Docker provides the environment in which the software runs.

## Get started

You need [Docker](https://docs.docker.com/get-docker/) and a Bash terminal
(Git Bash or WSL on Windows). Open it in `Sajelly/` and run:

```sh
./sajelly-cli setup
```

Wait for `Sajelly is ready`. If Docker requires `sudo`, use it before each
command. If you have an older Compose-based environment, run its
`./sajelly-cli down` from the old checkout before switching.

## Everyday commands

| What you want | How | What happens |
| --- | --- | --- |
| Prepare your environment | `./sajelly-cli setup` | Creates the environment and installs the backend. |
| Verify your work | `./sajelly-cli test` | Installs current dependencies and runs the tests. |
| Run Sajelly | `./sajelly-cli run` | Starts the backend and reloads it when source files change. |
| Investigate a problem | `./sajelly-cli debug` | Starts the backend for debugger attachment, without live reload. |
| Clean up | `./sajelly-cli down` | Removes the container and its image, keeping your project files. |

Add `back` to select the backend. The frontend is not yet runnable.
One container serves one checkout at a time; run setup from another checkout
to switch. Git stays on the host.

After starting the server, open [the health endpoint](http://127.0.0.1:8000/api/health).
Expect `{"status":"ok"}`. Press Ctrl+C to stop the server in a terminal.
A server started without a terminal can keep running; down removes it.

## 🐛 Debug

Run `./sajelly-cli debug`. In VS Code, open the host `Sajelly/` folder,
install the Python Debugger extension and choose
[Attach to Sajelly in Docker](../.vscode/launch.json).

To work inside the container instead, install the VS Code Dev Containers
extension, choose **Dev Containers: Attach to Running Container**, select
`sajelly-dev`, and open `/workspaces/Sajelly`. The CLI owns setup and cleanup;
VS Code only attaches.

## How it works

The [Dockerfile](Dockerfile) defines the Python environment.
The [CLI](sajelly-cli) builds and runs it, shares the project files and
publishes the API (8000) and debugger (5678) only on the host loopback address.
On Linux it matches your user and group IDs so generated files belong to you.

If a command fails, include the command and error in a
[GitHub issue](https://github.com/HUMANIAM/WebAcademy/issues/new).
