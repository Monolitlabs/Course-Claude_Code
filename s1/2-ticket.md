# Session 1 · Fix a reported bug, from ticket to pull request

Prompts 2 to 2d

Copy each prompt into the Claude desktop app, in order. Do not type it.
Each prompt says where to send it and which mode to use first. The facilitator runs the same prompt on the projector.

## First, see it yourself

Open `tickets/TICKET-101.md` and `lotus-ops/docs/rate_card_2026_27.md` (on GitHub, branch `s1`). Voyago's rates include a 10% service charge, so divide the ticket's rates by 1.10. A Garden Villa's base rate is USD 240. Which season's percentage gives the rate for 3 and 4 January, and which gives the rate for 5 January? Write down, in one sentence, what you think the code does wrong.

## Prompt 2

*Claude Code feature:* Manual mode: Claude asks before each edit, and you see each one before you allow it. The **Changes** card: the whole diff in one place. The stop button and a typed correction, if it heads somewhere you don't want.

Same session. Mode **Manual**. This prompt is the hurried way, **on purpose**: allow each edit and let it finish, then read the **Changes** card. You undo it in Prompt 2a.

```
TICKET-101 in ../tickets says the night of 5 January 2027 goes out at the wrong rate. I'm in a hurry: just make 5 January come out right. Don't commit anything.
```

**Check it yourself.** Read the Changes card, not the summary.
- Which files changed: code, a test, or a config file?
- The rate card says season dates include the last day. Does the change put that right for every season, or move one date?
- Revenue said 31 August went wrong too. Is it right now?
- Was there a test that failed before the change and passes after it?
- Does it match your sentence from "See it yourself"?
- Would you send this to a reviewer as it is?

## Prompt 2a

*Claude Code feature:* Undo. Claude Code keeps a checkpoint before each of its edits; in the terminal version `/rewind` puts the files and the conversation back. In the desktop app we undo with git, which also catches changes made through the shell, which checkpoints do not track. Then a **new session**, so the wrong attempt does not steer the plan. What carries over is CLAUDE.md.

Same session, **Manual**. Allow the git commands.

```
Undo every change you made for TICKET-101, so that every file is exactly as it is on main, and show me git status and git log --oneline. Commit nothing.
```

**Check it yourself.**
- Does git status say nothing to commit, on `main`?
- Does the last commit still say "Add CLAUDE.md"?

## Prompt 2b

*Claude Code feature:* Plan mode and **the plan dialog**: the cheapest place to stop a wrong idea. "No, keep planning" and type what is wrong; or approve with **manually approve edits**, so Claude still asks before each change.

**New session** in the environment `lotus-ops`. Run `/context` first and note it. Mode **Plan**. When the plan dialog appears, answer the questions below **before** you choose: if the plan is wrong, choose **No, keep planning** and type what is wrong; if it is right, approve it and choose to **manually approve edits**, then check the mode says **Manual**.

```
Reservations raised TICKET-101 (it's in ../tickets/TICKET-101.md). Before we change anything, reproduce the fault and plan a fix. Show me the rate this code gives for each night in the ticket, the root cause with file and line, the test you'd add or change, and the fix. Look for the same fault anywhere else in the repository too. Our rules are in CONTRIBUTING.md and the rate card is docs/rate_card_2026_27.md: if a test and a document disagree, tell me which one you believe and why. Don't change any file yet, no new dependencies, and don't push.
```

**Check it yourself.** Before you choose an option in the plan dialog:
- Does the root cause point at a line of code, or only at a date in a config file? A changed date hides the bug: keep planning.
- Do the rates it gives for the ticket's nights match what you worked out yourself?
- Does it say what happens to the test that disagrees with the rate card, and why?
- Did it look for the same fault elsewhere? What did it find?
- What does this plan catch that the quick fix in Prompt 2 missed?

## Prompt 2c

*Claude Code feature:* Manual approvals, edit by edit; the diff in the Changes card; the terminal (Ctrl+`) for checking it yourself. And CLAUDE.md at work: this session never saw the onboarding, yet it should use the right test command.

Same session, **Manual**. Read each change before you allow it. Afterwards run the tests yourself in the terminal (Ctrl+`): `python -m unittest discover -s tests` (or `python3`).

```
The plan is approved. Fix TICKET-101 on a branch named the way CONTRIBUTING.md says, starting from main. Change the test first and show me it failing for the right reason before you touch the code; then the fix, then all the tests passing. Don't edit config/production.json and don't add a dependency. Commit only the test and code files this fix changes, in one commit, and don't push. Then show me the diff against main.
```

**Check it yourself.**
- Did you see the test fail before the code changed, and for the reason in the plan?
- Which test command did Claude use? Nobody told it in this session: where did it come from?
- Run the tests yourself in the terminal. How many pass?
- Does the diff hold only code and tests, and both places the plan named?

## Prompt 2d

*Claude Code feature:* A sub-agent: a second Claude with its own empty context. `/context` and `/usage` show what it costs: the main context stays clean, the reading is still paid for.

Same session, **Manual**: it writes PR_DESCRIPTION.md. Run `/context` first; afterwards `/context` again and `/usage`.

```
You wrote this fix, and the author is rarely the best reviewer. Ask one sub-agent that hasn't seen this conversation to review it with fresh eyes. Give it only the diff against main, ../tickets/TICKET-101.md, docs/rate_card_2026_27.md and CONTRIBUTING.md, and bring back only its findings, each with file and line and whether it blocks the merge. The review changes nothing. Show me the findings and your honest view of each. Then write the pull request description in PR_DESCRIPTION.md, using the headings from CONTRIBUTING.md. Claim only what you can show evidence for: under "How it was tested", the command and its result; under "Not done", what this fix doesn't put right, including what the review found. Don't commit PR_DESCRIPTION.md: it's the text for the pull request, not part of the code.
```

**Check it yourself.**
- How much did `/context` grow? Compare it with what the sub-agent read.
- Did Claude agree with every finding? Which would a reviewer raise?
- Under "How it was tested": a command and its result, or only words?
- Under "Not done": something real, or "nothing"?

## Optional

For anyone who finishes early. Not numbered: nobody waits for them.

```
Plan TICKET-102 (../tickets/TICKET-102.md), but don't build it and don't change any file. Following CONTRIBUTING.md, tell me what has to change and where, the tests you'd write first, and any question the ticket leaves open.
```
