"""Build the CLI that a released desktop app ships, on the host the app is built for.

The binary is started once against an empty FREEHAND_HOME: a bundle that cannot run is worth finding here rather
than in an installed app.
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

DESKTOP = Path(__file__).resolve().parents[1]
ROOT = DESKTOP.parent
BINARY = DESKTOP / "runtime" / "freehand" / ("freehand.exe" if os.name == "nt" else "freehand")

ARGS = [
    "--noconfirm", "--clean", "--onedir", "--name", "freehand",
    "--distpath", str(DESKTOP / "runtime"), "--workpath", str(DESKTOP / ".pyinstaller"),
    "--specpath", str(DESKTOP / ".pyinstaller"),
    "--collect-all", "freehand", "--collect-all", "anthropic", "--collect-all", "prompt_toolkit",
    "--collect-all", "rich", "--hidden-import", "freehand.terminal_child",
    "--hidden-import", "freehand.__main__", str(DESKTOP / "bundle_entry.py"),
]


def main():
    from PyInstaller.__main__ import run
    run(ARGS)
    with tempfile.TemporaryDirectory() as home:
        subprocess.run([str(BINARY), "--version"], check=True, cwd=ROOT,
                       env={**os.environ, "FREEHAND_HOME": home})
    return 0


if __name__ == "__main__":
    sys.exit(main())
