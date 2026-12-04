"""Makes lotus-ops ready for Session 2: the repository as the team left it at the end of Session 1.

Run it once before Session 2, from this folder, in a terminal:  python setup_session_2.py
(on some laptops: python3, or py on Windows). It needs git, and the folder lotus-ops next to this folder.

It turns lotus-ops into a git repository with the history of Session 1:
  main                      Initial import, Add CLAUDE.md, and the team's set-up merged in during the week
  fix/TICKET-101-peak-end   the TICKET-101 fix, test first
  chore/claude-setup        the team's hook and permission rules, then the /ticket skill
and then adds a colleague's pull request as the branch feat/TICKET-102-coral-point.
It leaves you on main, which has the hook, the permission rules and /ticket. Nothing is pushed.
"""
import shutil
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
result = here / "session-1-result"
repo = here.parent / "lotus-ops"
FIX = "fix/TICKET-101-peak-end"
SETUP = "chore/claude-setup"
WHO = ["-c", "user.name=lotus-dev", "-c", "user.email=dev@lotusbay.example"]


def git(*args, check=True):
    return subprocess.run(["git", *args], cwd=repo, check=check, capture_output=True, text=True)


def commit(message, *paths):
    for path in paths:
        source = result / path
        target = repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    git("add", "--", *paths)
    git(*WHO, "commit", "--quiet", "-m", message)


if shutil.which("git") is None:
    sys.exit("git is not installed. Install it, then run this again.")
if not (repo / "rate_sync").is_dir():
    sys.exit("Cannot find the folder lotus-ops next to this folder. Run this from the setup folder of the Session 2 download.")
if (repo / ".git").exists():
    sys.exit("lotus-ops is already a git repository. Nothing to do.")

try:
    git("init", "--quiet")
    git("checkout", "--quiet", "-b", "main")
    git("add", "-A")
    git(*WHO, "commit", "--quiet", "-m", "Initial import")
    commit("Add CLAUDE.md", "CLAUDE.md")

    git("checkout", "--quiet", "-b", FIX, "main")
    commit("fix(TICKET-101): the last day of a season belongs to the season",
           "tests/test_rates.py", "tests/test_channels.py", "rate_sync/rates.py", "rate_sync/channels.py")

    git("checkout", "--quiet", "-b", SETUP, "main")
    commit("Add team hook and permission rules", ".claude/settings.json", ".claude/hooks/protect_files.py")
    commit("Add ticket skill", ".claude/skills/ticket/SKILL.md")

    git("checkout", "--quiet", "main")
    git(*WHO, "merge", "--quiet", "--no-ff", SETUP, "-m", "Merge chore/claude-setup: the team's Claude Code set-up")
except subprocess.CalledProcessError as err:
    shutil.rmtree(repo / ".git", ignore_errors=True)
    sys.exit("Set-up failed: " + (err.stderr or "").strip() + ". Ask the facilitator.")

review = subprocess.run([sys.executable, "make_review_branch.py"], cwd=here.parent / "4-review",
                        capture_output=True, text=True)
if review.returncode != 0:
    sys.exit("lotus-ops is ready, but the colleague's pull request was not added: "
             + (review.stdout + review.stderr).strip())

print("Ready. lotus-ops has the branches main, " + FIX + ", " + SETUP + " and feat/TICKET-102-coral-point.")
print("You are on main, with the team's hook, permission rules and /ticket.")
