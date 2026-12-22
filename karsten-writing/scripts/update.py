"""Update a standalone Karsten Writing install from the main branch."""

import fcntl
import os
from pathlib import Path
import subprocess
import tempfile

SOURCE = "https://github.com/kbdevs/karsten-skills.git"
ROOT = Path(__file__).resolve().parents[1]
SKILL = "karsten-writing"


def update():
    # Keep the index, downloaded history and all local work out of the user's repo.
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_TERMINAL_PROMPT="0", GIT_ASKPASS="/usr/bin/false", GCM_INTERACTIVE="never")

    def git(*args):
        return subprocess.run(
            ["git", "-c", "core.hooksPath=/dev/null", *args], cwd=ROOT,
            env=env, stdin=subprocess.DEVNULL, capture_output=True, check=True,
            timeout=8, text=True,
        ).stdout.strip()

    # A skills folder can be a Git repo without tracking this installation.
    # Check both its index and HEAD before switching to the temporary index.
    tracked = (ROOT.parent / ".git").exists() and git(
        "ls-files", "--cached", "--with-tree=HEAD", "--", "."
    )

    with tempfile.TemporaryDirectory() as tmp:
        git("clone", "--quiet", "--bare", "--depth=1", "--no-tags",
            "--branch", "main", SOURCE, tmp)
        env.update(GIT_DIR=tmp, GIT_WORK_TREE=str(ROOT))
        latest = git("rev-parse", f"HEAD:{SKILL}")
        files = git("ls-tree", "-r", latest).splitlines()
        if not all(line.startswith(("100644 blob ", "100755 blob ")) for line in files):
            return "Skipped an update containing links or special files."
        for path in ("SKILL.md", "references/style-guide.md", "scripts/update.py"):
            git("cat-file", "-e", f"{latest}:{path}")

        # Compare complete directory trees. No version file is needed for copied installs.
        git("add", "-f", "-A", "--", ".", ":(exclude,glob)**/.DS_Store",
            ":(exclude,glob)**/__pycache__/**")
        local = git("write-tree")
        if local == latest:
            return "Current."
        # Only fetch history if the installation differs from the current version.
        if git("rev-parse", "--is-shallow-repository") == "true":
            git("fetch", "--quiet", "--no-tags", "--unshallow", "origin", "main")
        history = git("rev-list", "--objects", "--first-parent", "HEAD", "--", SKILL)
        if f"{local} {SKILL}" not in history.splitlines():
            return "Skipped update. The local copy has changes or unknown history."
        if tracked:
            return "Update available. This is a source checkout. Sync it in Git."

        # Two-tree checkout honors changes made after the comparison.
        git("read-tree", "-m", "-u", local, latest)
        return "Updated. Reload SKILL.md and any guides already open."


if __name__ == "__main__":
    try:
        directory = os.open(ROOT, os.O_RDONLY)
        try:
            fcntl.flock(directory, fcntl.LOCK_EX | fcntl.LOCK_NB)
            print(update())
        finally:
            os.close(directory)
    except BlockingIOError:
        print("Another check is running. Use the installed copy.")
    except (OSError, subprocess.SubprocessError):
        print("Could not sync Karsten Writing. Use the installed copy.")
