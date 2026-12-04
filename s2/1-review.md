# Session 2 · A colleague's pull request

Prompts 0 to 1a

Copy each prompt into the Claude desktop app, in order. Do not type it.
Each prompt says where to send it and which mode to use first. The facilitator runs the same prompt on the projector.

## Prompt 0

**New session** in the environment `lotus-ops-s2`. Mode **Plan**. Allow each command once. You should see four branches and be on `main`; if not, tell the facilitator.

```
Before we start, check where you're working, and don't change anything. Tell me the full path of the folder you're in, which git branch I'm on, list all the branches, and show me git status. Then tell me whether .claude/settings.json has a hook in it, whether there is a skill in .claude/skills/ticket, and whether you can see the folders ../4-review, ../5-guardrails and ../team-skills.
```

## Prompt 1

Same session. Switch the mode to **Manual**: Claude may switch branch to run the tests. Copy it into the prompt box and wait for the findings.

```
/code-review feat/TICKET-102-coral-point
```

## Prompt 1a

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
