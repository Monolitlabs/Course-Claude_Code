# Session 2 · Automate: work that runs without you

Prompt 5

Copy the command into the terminal, in one piece. Do not type it.
The facilitator runs the same command on the projector.

## Prompt 5

In the **terminal**, not the prompt box: in a session in `lotus-ops-s2`, open it with Ctrl+` (it opens in `lotus-ops`). Paste the whole line and press Enter. Needs the Claude Code CLI, installed and signed in before the session (see README.txt).

```
claude -p "Review the commits on the branch feat/TICKET-102-coral-point that are not on main. Check them against CONTRIBUTING.md and the ticket, ../4-review/TICKET-102.md. Look for correctness bugs at the edges of date ranges, rules applied to one partner and not the other, edits to protected files, new dependencies, deleted or weakened tests, and secrets written to logs. Do not edit any file. List each finding with its file and line, and mark it blocking or not." --add-dir ../4-review --allowedTools "Read,Grep,Glob,Bash(git diff *),Bash(git log *),Bash(git status *)" --permission-mode dontAsk --max-turns 15
```
