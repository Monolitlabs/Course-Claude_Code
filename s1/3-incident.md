# Session 1 · Investigate an incident without changing anything

Prompts 3 and 3a

This block, you write the main prompt yourself. Prompt 3a you copy whole.
Each prompt says where to send it and which mode to use first.

## First, see it yourself

Open `ops-incident/incident_note.txt` (on GitHub, branch `s1`). It offers three explanations. Pick the one you believe, and write down what evidence would prove you wrong.

## Prompt 3 · write it yourself

*Claude Code feature:* Your own prompt. A **new session**: an empty context, because the ticket work has nothing to do with this. `@` mentions to point Claude at a file. Plan mode as the safety net: whatever the prompt says, nothing changes.

**New session** in the environment `lotus-ops`. Mode **Plan** for the whole block: nothing changes, whatever your prompt says.

Three minutes. A good investigation prompt says:
- **What you need:** what happened on the morning of 10 December, and whether it happens again on the next nightly run.
- **Where to look:** the evidence in `../ops-incident`, starting from `incident_note.txt`; `lotus-ops` is the code that ran. Type `@` to point at a file.
- **The limits:** read only, in both folders; change nothing.
- **What counts as evidence:** the file behind every claim; what the evidence shows, kept apart from what it only suggests; evidence for and against each explanation in the note.
- **What to bring back:** a timeline with a source on each line, the root cause, yes or no for the next run, and one question the evidence cannot answer.

Stuck after three minutes? Copy this one, then compare it with yours:

```
Something went wrong on the morning of 10 December, and I need to know what happened and whether it will happen again on the next nightly run. The evidence is in ../ops-incident (incident_note.txt describes what people saw), and lotus-ops is the code that ran. Read only, in both folders, and name the file behind every claim. Keep what the evidence shows apart from what it only suggests. Give me a timeline with a source for each line, the root cause, the evidence for and against each explanation in the note, whether it happens again on the next run, and one question you couldn't answer from here.
```

**Check it yourself.**
- Does every line of the timeline name a file?
- The explanation you picked from the note: what evidence is there for it, and against it?
- Will it happen again on the next run, yes or no? On what evidence?
- Compare your prompt with the ready one. What did yours leave out, and did the answer suffer for it?

## Prompt 3a

*Claude Code feature:* A follow-up in the same session: the evidence is already in the context, so a short prompt is enough.

Same session, still **Plan**.

```
Using the same evidence, is there anything here that will become the next incident, even though it didn't cause this one? Still read only. Tell me what it is, when it happens and the evidence, and show your arithmetic.
```

**Check it yourself.**
- Does it give a date, with the numbers and the file each comes from?
- Redo one step of the arithmetic yourself. Does it hold?

## Optional

For anyone who finishes early. Not numbered: nobody waits for them.

```
Write a one-page incident report for the duty manager, in plain words, from what you found. Put it in your answer, not in a file.
```
