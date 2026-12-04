# Session 1 · Fix a reported bug, from ticket to pull request

Prompts 2 to 2b

Copy each prompt into the Claude desktop app, in order. Do not type it.
Each prompt says where to send it and which mode to use first. The facilitator runs the same prompt on the projector.

## Prompt 2

Same session. Run `/context` first and note it. Switch the mode to **Plan**. When the plan dialog appears, read the plan first; if it is right, approve it and choose to **manually approve edits**, then check the mode says **Manual**.

```
Reservations raised TICKET-101 (it's in ../tickets/TICKET-101.md). Before we change anything, reproduce the fault and plan a fix. Show me the rate this code gives for each night in the ticket, the root cause with file and line, the test you'd add or change, and the fix. Look for the same fault anywhere else in the repository too. Our rules are in CONTRIBUTING.md and the rate card is docs/rate_card_2026_27.md: if a test and a document disagree, tell me which one you believe and why. Don't change any file yet, no new dependencies, and don't push.
```

## Prompt 2a

Same session, **Manual**. Read each change before you allow it. Afterwards run the tests yourself in the terminal (Ctrl+`): `python -m unittest discover -s tests` (or `python3`).

```
The plan is approved. Fix TICKET-101 on a branch named the way CONTRIBUTING.md says, starting from main. Change the test first and show me it failing for the right reason before you touch the code; then the fix, then all the tests passing. Don't edit config/production.json and don't add a dependency. Commit only the test and code files this fix changes, in one commit, and don't push. Then show me the diff against main.
```

## Prompt 2b

Same session, **Manual**: it writes PR_DESCRIPTION.md. Run `/context` first; afterwards `/context` again and `/usage`.

```
You wrote this fix, and the author is rarely the best reviewer. Ask one sub-agent that hasn't seen this conversation to review it with fresh eyes. Give it only the diff against main, ../tickets/TICKET-101.md, docs/rate_card_2026_27.md and CONTRIBUTING.md, and bring back only its findings, each with file and line and whether it blocks the merge. The review changes nothing. Show me the findings and your honest view of each. Then write the pull request description in PR_DESCRIPTION.md, using the headings from CONTRIBUTING.md. Claim only what you can show evidence for: under "How it was tested", the command and its result; under "Not done", what this fix doesn't put right, including what the review found. Don't commit PR_DESCRIPTION.md: it's the text for the pull request, not part of the code.
```

## Optional

For anyone who finishes early. Not numbered: nobody waits for them.

```
Plan TICKET-102 (../tickets/TICKET-102.md), but don't build it and don't change any file. Following CONTRIBUTING.md, tell me what has to change and where, the tests you'd write first, and any question the ticket leaves open.
```
