# Freehand for Windows (unofficial)

**Not affiliated with, sponsored or endorsed by Microsoft.** [FreeHand](https://github.com/microsoft/FreeHand) is
Microsoft's project; this repository is a branch of it where native Windows support is developed and built.

## What it adds

The agent loop, the prompt and the interfaces are upstream's. On Windows this branch makes them native:

- `freehand` installs and runs with the bash Git for Windows brings: the model's commands, hooks, `!commands` and the
  integrated terminals.
- Integrated terminals use a ConPTY, so Ctrl-C, resize, exit status and owner isolation behave as they do on POSIX.
- The clipboard is Win32 in both directions: `/copy` and a pasted screenshot need no helper program on `PATH`.
- `freehand acp` runs where an editor's pipes are, and the client's stream stays out of the children it starts.
- The desktop app builds for Windows: a per-user NSIS installer, an NSIS update feed, and the bundled CLI
  (`freehand.exe`).
- CI runs the core suite on `windows-latest`, and the installer job runs `install.ps1` too.

## Install

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://raw.githubusercontent.com/xiaozou-second/freehand-windows/main/install.ps1 | iex"
```

It installs `uv`, Freehand, and Git for Windows (with winget) when the bash the model's commands run in is missing.
Sessions, settings and credentials are kept in `%USERPROFILE%\.freehand`.

## Build from source

```sh
git clone https://github.com/xiaozou-second/freehand-windows
cd freehand-windows
uv sync --extra dev
uv run pytest -q tests/test_host.py tests/test_clipboard.py tests/test_terminal.py
cd desktop && npm ci && npm run dist
```

`npm run dist` needs Node 22.12 or newer and writes the installer to `desktop/dist`.

## Status and upstream

The Windows work is kept as separate commits so it can be rebased on `microsoft/FreeHand` `main` and sent upstream.
Nothing here is a release of the upstream project; report Windows problems in this repository.

The desktop release workflow still publishes to the upstream repository. Before building installers meant to be
published here, change `build.publish` in `desktop/package.json`, `REPO` in `desktop/scripts/release-updates.js` and
`RELEASES`/`API` in `desktop/updates.js`.
