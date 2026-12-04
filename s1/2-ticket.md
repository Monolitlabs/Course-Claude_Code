# Session 1 · Fix a reported bug, from ticket to pull request

Prompts 4 to 7

Copy each prompt into the Claude desktop app, in order. Do not type it.
Each prompt says where to send it and which mode to use first. The facilitator runs the same prompt on the projector.

## Prompt 4

Same session as the onboarding. Run `/context` first and note it. Mode **Plan**. Read the plan before you approve it, then set the mode to **Manual**.

```
Reservations raised TICKET-101 (it's in ../tickets/TICKET-101.md). Before we change anything, reproduce the fault and plan a fix. Show me the rate this code gives for each night in the ticket, the root cause with file and line, the test you'd add or change, and the fix. Look for the same fault anywhere else in the repository too. Our rules are in CONTRIBUTING.md and the rate card is docs/rate_card_2026_27.md: if a test and a document disagree, tell me which one you believe and why. Don't change any file yet, no new dependencies, and don't push.
```

## Prompt 5

Mode **Manual**. Then read the diff (the `+ −` count in the Changes card) and run the tests yourself in the terminal (Ctrl+`): `python -m unittest discover -s tests` (or `python3`).

```
The plan is approved. Fix TICKET-101 on a branch named the way CONTRIBUTING.md says, starting from main. Change the test first and show me it failing for the right reason before you touch the code; then the fix, then all the tests passing. Don't edit config/production.json and don't add a dependency. Commit only the test and code files this fix changes, in one commit, and don't push. Then show me the diff against main.
```

## Prompt 6

Same session. Mode **Plan**: a review changes nothing. Run `/context` first, then afterwards `/context` again and `/usage`.

```
You wrote this fix, and the author is rarely the best reviewer. Ask one sub-agent that hasn't seen this conversation to review it with fresh eyes. Give it only the diff against main, ../tickets/TICKET-101.md, docs/rate_card_2026_27.md and CONTRIBUTING.md, and bring back only its findings, not the files it read. Nothing gets changed. I want each finding with file and line and whether it blocks the merge, and then your honest view: which findings you agree with, which you don't, and why.
```

## Prompt 7

Same session. Mode **Manual**. Afterwards run `/context` again and compare it with the start.

```
Write the pull request description in PR_DESCRIPTION.md, using the headings from CONTRIBUTING.md. Claim only what you can show evidence for. Under "How it was tested", give the command and its result. Under "Not done", say what this fix doesn't put right, including what the review found, and what still needs evidence before release. Don't commit PR_DESCRIPTION.md: it's the text for the pull request, not part of the code.
```

## Optional

For anyone who finishes early. Not numbered: nobody waits for them.

```
Plan TICKET-102 (../tickets/TICKET-102.md), but don't build it and don't change any file. Following CONTRIBUTING.md, tell me what has to change and where, the tests you'd write first, and any question the ticket leaves open.
```
