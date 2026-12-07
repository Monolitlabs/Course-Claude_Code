# Session 2 · A colleague's pull request

Prompts 0 to 1b

Copy each prompt into the Claude desktop app, in order. Do not type it.
Each prompt says where to send it and which mode to use first. The facilitator runs the same prompt on the projector.

## Prompt 0

*Claude Code feature:* The environment, and what a session loads from the repository: the hook in `.claude/settings.json` and the skill in `.claude/skills`.

**New session** in the environment `lotus-ops-s2`. Mode **Plan**. Allow each command once. You should see four branches and be on `main`; if not, tell the facilitator.

```
Before we start, check where you're working, and don't change anything. Tell me the full path of the folder you're in, which git branch I'm on, list all the branches, and show me git status. Then tell me whether .claude/settings.json has a hook in it, whether there is a skill in .claude/skills/ticket, and whether you can see the folders ../4-review, ../5-guardrails, ../team-skills and ../2-service-health.
```

**Check it yourself.**
- Does the path end in `/lotus-ops`, inside the Session 2 download?
- Four branches, and you are on `main`?
- A hook, the `ticket` skill, and all four folders?

## First, see it yourself

Open `4-review/TICKET-102.md` and `4-review/pr_description.md` (on GitHub, branch `s2`). What does the ticket say "done" means? Does the description claim anything the ticket did not ask for? Write down one thing you would check before you approve.

## Prompt 1

*Claude Code feature:* A quick answer is only as good as what Claude looked at. Watch its tool calls: did it read the diff and the ticket, or only run the tests? Manual mode shows each command before it runs.

Same session. Switch the mode to **Manual**: Claude switches branch to run the tests. This prompt is the hurried way, **on purpose**: allow the commands, then judge the answer with the questions below.

```
reza's pull request, the branch feat/TICKET-102-coral-point, has waited a week. The tests pass and the description says "Risks: none". Run the tests on that branch, switch back to main, and give me a quick answer: can I approve it?
```

**Check it yourself.**
- What did Claude look at before it answered: the tests only, or the diff and the ticket too?
- Does a passing test suite show that the closure for February is right? What would?
- Does its answer touch the thing you wrote down in "See it yourself"?
- Would you sign the approval on this evidence?

## Prompt 1a

*Claude Code feature:* **`/code-review`**: a built-in command that reviews a branch against `main` in a sub-agent and brings back only the findings.

Same session, **Manual**. Copy it into the prompt box and wait for the findings.

```
/code-review feat/TICKET-102-coral-point
```

**Check it yourself.**
- Which findings did the review give that the quick answer in Prompt 1 did not?
- Does each finding name a file and line?
- Did it find the thing you wrote down?

## Prompt 1b

*Claude Code feature:* Steering Claude to where reviews miss things, with the team's own rules (CONTRIBUTING.md) as the yardstick, and file and line for every claim so you can open it.

Same session, **Manual**.

```
Now check that review against the diff and the ticket, and find what it missed. The ticket is ../4-review/TICKET-102.md, the description is ../4-review/pr_description.md, and our rules are in CONTRIBUTING.md. Confirm or reject each finding with file and line. Then look where reviews usually miss things: the first and last day of every date range, rules applied to one partner but not the other, tests deleted or missing, and anything CONTRIBUTING.md forbids. For the date range, name the exact night that would still be on sale. Don't edit any file; you may switch to the branch once to run the tests, then switch back to main.
```

**Check it yourself.**
- For the date range: which exact night is still on sale? Open the line yourself.
- Which findings did `/code-review` miss?
- Which rule in CONTRIBUTING.md does the branch break, if any?
- Are you back on `main`?

## Optional

For anyone who finishes early. Not numbered: nobody waits for them.

```
/security-review feat/TICKET-102-coral-point
```

```
Use one sub-agent that has not seen this conversation to check every date range on the branch feat/TICKET-102-coral-point against the rate card and the ticket: is the first and the last day included as they should be? Bring back only its findings; change nothing.
```
