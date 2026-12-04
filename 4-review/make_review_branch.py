"""Adds a colleague's pull request to your own lotus-ops, as the branch feat/TICKET-102-coral-point, one commit ahead of main.

Run it once before Session 2, from this folder, in the Claude desktop app's terminal:  python make_review_branch.py
(on some laptops: python3). It needs the lotus-ops folder from Session 1 next to this folder.
It does not change main, and it leaves you on the branch you were on.
"""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
repo = here.parent / "lotus-ops"
BRANCH = "feat/TICKET-102-coral-point"


def git(*args, check=True):
    return subprocess.run(["git", *args], cwd=repo, check=check, capture_output=True, text=True)


if not (repo / ".git").exists():
    sys.exit("Cannot find lotus-ops from Session 1, with its git history, next to this folder. Unzip the Session 2 pack where lotus-ops is.")
if git("rev-parse", "--verify", "--quiet", BRANCH, check=False).returncode == 0:
    sys.exit("The branch " + BRANCH + " is already there. Nothing to do.")
base = next((b for b in ("main", "master") if git("rev-parse", "--verify", "--quiet", b, check=False).returncode == 0), None)
if base is None:
    sys.exit("lotus-ops has no main branch. Ask the facilitator.")
if git("status", "--porcelain", "--untracked-files=no").stdout.strip():
    sys.exit("lotus-ops has changes that are not committed. Ask Claude to commit them on their branch, then run this again.")
current = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
git("checkout", "--quiet", "-b", BRANCH, base)
try:
    git("apply", "--index", str(here / "ticket-102.patch"))
    git("-c", "user.name=reza", "-c", "user.email=reza@lotusbay.example", "commit", "--quiet", "-m", "feat(TICKET-102): add Coral Point")
except subprocess.CalledProcessError as err:
    git("reset", "--quiet", "--hard", check=False)
    git("checkout", "--quiet", current, check=False)
    git("branch", "-D", BRANCH, check=False)
    sys.exit("The pull request could not be added: " + (err.stderr or "").strip() + ". Nothing was changed. Ask the facilitator.")
git("checkout", "--quiet", current)
print("Ready. The branch " + BRANCH + " is one commit ahead of " + base + ". You are still on " + current + ".")
