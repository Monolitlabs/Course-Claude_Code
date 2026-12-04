"""Makes lotus-ops ready for Session 1. Run it once, before the session.

In a terminal, from anywhere:  python setup/setup_session_1.py
(on some laptops: python3, or py on Windows). In the Claude desktop app's terminal (Ctrl+`),
which opens in lotus-ops, the command is:  python ../setup/setup_session_1.py

What it does:
  1. checks that git and Python 3.10 or later are installed
  2. turns lotus-ops into a git repository on the branch main, with one commit "Initial import"
  3. if git does not know your name yet, sets a name for this repository only, so commits work in class
  4. runs the tests: 17 should pass
It changes nothing outside lotus-ops and pushes nothing. If lotus-ops is already a git repository,
it only checks it and runs the tests again.
"""
import shutil
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
repo = here.parent / "lotus-ops"


def git(*args, check=True):
    return subprocess.run(["git", *args], cwd=repo, check=check, capture_output=True, text=True)


def stop(message):
    print()
    print("NOT READY: " + message)
    sys.exit(1)


print("Session 1 set-up")
print("----------------")

if sys.version_info < (3, 10):
    stop("Python %d.%d is too old. Install Python 3.10 or later, then run this again." % sys.version_info[:2])
print("Python %d.%d: OK" % sys.version_info[:2])

if shutil.which("git") is None:
    stop("git is not installed. Install it (on Windows: Git for Windows), then run this again.")
print("git: OK")

if not (repo / "rate_sync").is_dir():
    stop("Cannot find the folder lotus-ops next to the setup folder. Unzip the whole download and run this from it.")

if (repo / ".git").exists():
    print("lotus-ops is already a git repository: nothing to set up, checking it only.")
else:
    try:
        git("init", "--quiet")
        git("checkout", "--quiet", "-b", "main")
        if not git("config", "user.name", check=False).stdout.strip():
            git("config", "user.name", "Course participant")
            print("git did not know your name: set to 'Course participant' for lotus-ops only.")
        if not git("config", "user.email", check=False).stdout.strip():
            git("config", "user.email", "participant@course.example")
        git("add", "-A")
        git("commit", "--quiet", "-m", "Initial import")
    except subprocess.CalledProcessError as err:
        shutil.rmtree(repo / ".git", ignore_errors=True)
        stop("git failed: " + (err.stderr or "").strip())
    print("lotus-ops is now a git repository, branch main, commit 'Initial import'.")

branch = git("branch", "--show-current").stdout.strip()
tests = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=repo,
                       capture_output=True, text=True)
last = [l for l in tests.stderr.strip().splitlines() if l.strip()][-2:]
print("Tests: " + " / ".join(last))
if tests.returncode != 0:
    stop("the tests did not pass. Send the facilitator the lines above.")

print()
print("READY. Branch: " + branch + ". Send the facilitator this line and the Tests line above.")
print("Next: in the Claude desktop app, make the environment lotus-ops with the folders")
print("lotus-ops (first), tickets, ops-incident and team-setup. Not setup.")
