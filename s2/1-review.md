# Session 2 · A colleague's pull request

Prompts 1 and 2

Copy each prompt into the Claude desktop app, in order. Do not type it.
Each prompt says where to send it and which mode to use first. The facilitator runs the same prompt on the projector.

## Prompt 1

New session in the environment `lotus-ops-s2`. Mode **Manual**: the review changes no file, but Claude switches branch to run the tests. Type it in the prompt box and wait for the findings.

```
/code-review feat/TICKET-102-coral-point
```

## Prompt 2

Same session, **Manual**.

```
Now check that review against the diff and the ticket, and find what it missed. The ticket is ../4-review/TICKET-102.md, the description is ../4-review/pr_description.md, and our rules are in CONTRIBUTING.md. Confirm or reject each finding with file and line. Then look where reviews usually miss things: the first and last day of every date range, rules applied to one partner but not the other, tests deleted or missing, and anything CONTRIBUTING.md forbids. For the date range, name the exact night that would still be on sale. Don't edit any file; you may switch to the branch once to run the tests, then switch back to main.
```

## Optional

For anyone who finishes early. Not numbered: nobody waits for them.

```
/security-review feat/TICKET-102-coral-point
```

```
Use one sub-agent that has not seen this conversation to check every date range on the branch feat/TICKET-102-coral-point against the rate card and the ticket: is the first and the last day included as they should be? Bring back only its findings; change nothing.
```
