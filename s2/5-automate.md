# Session 2 · Automate: work that runs without you

Prompt 5

Copy the command into the terminal, in one piece. Do not type it.
The facilitator runs the same command on the projector.

## First, see it yourself

Read the Prompt 5 line in `s2/5-automate.md` before you paste it. Which tools may it use? What happens when it wants something else, such as running the tests? How long can it run? Could it edit a file, or push?

## Prompt 5

*Claude Code feature:* The **Claude CLI**: `claude -p` runs once and prints the answer; `--allowedTools` approves only the tools named; `--permission-mode dontAsk` refuses anything that would have asked a person; `--max-turns` caps how long it runs, and so what it can cost. It reads the same CLAUDE.md, skills and settings as the app.

In the **terminal**, not the prompt box: in a session in `lotus-ops-s2`, open it with Ctrl+` (it opens in `lotus-ops`). Paste the whole line and press Enter. Needs the Claude Code CLI, installed and signed in before the session (see README.txt).

```
claude -p "Review the commits on the branch feat/TICKET-102-coral-point that are not on main. Check them against CONTRIBUTING.md and the ticket, ../4-review/TICKET-102.md. Look for correctness bugs at the edges of date ranges, rules applied to one partner and not the other, edits to protected files, new dependencies, deleted or weakened tests, and secrets written to logs. Do not edit any file. List each finding with its file and line, and mark it blocking or not." --add-dir ../4-review --allowedTools "Read,Grep,Glob,Bash(git diff *),Bash(git log *),Bash(git status *)" --permission-mode dontAsk --max-turns 15
```

**Check it yourself.**
- Were you asked to approve anything?
- Did it say something was refused? Which limit refused it?
- How many of the seven findings from 1b did it give, with nobody steering?
- Is `git status` still clean?

## Try it yourself

The message the facilitator sent to the Projects coordinator at the start of the session. To send it yourself you need Projects on your Claude account (on a Karma seat your Owner switches it on; on a personal Pro or Max account you turn it on yourself), a copy of `lotus-ops` on github.com that you can push to, with the Claude GitHub App installed, and a project with that repository added. Then review each thread's pull request before you accept it: does each new test fail on the old code? Is anything in the runbook invented?

```
Two separate jobs on lotus-ops, one thread each, each with its own pull request.

First, tests. The rate and channel code changed in TICKET-101. Review the test coverage for rate_sync/rates.py and rate_sync/channels.py and add the tests that are missing. Add tests only: change no code under rate_sync/. In the pull request, list the boundaries now covered and any still not covered.

Second, a runbook entry for the on-call developer, for a nightly run that reads a stale export. Here is what happened on 10 December: the vendor's PMS export, which used to arrive before 02:00, arrived after it. The 02:00 run took the newest file in the inbox, which was the 9 December export, and reported success. TripNest showed the day-old availability all morning and took two bookings for Family Villas at Jade Cove that were already full. IT ran the sync by hand at 09:40, which put it right. Write it in a new file, docs/runbook.md, and change nothing else. Use only what this repository and the summary above show; where you'd need something neither shows, such as a phone number, leave a marked gap. The entry says how to spot it, how to confirm it, what to do, and who to call.
```
