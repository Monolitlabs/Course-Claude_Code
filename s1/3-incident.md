# Session 1 · Investigate an incident without changing anything

Prompts 3 and 3a

Copy each prompt into the Claude desktop app, in order. Do not type it.
Each prompt says where to send it and which mode to use first. The facilitator runs the same prompt on the projector.

## Prompt 3

**New session** in the environment `lotus-ops`. Mode **Plan** for the whole block: nothing changes.

```
Something went wrong on the morning of 10 December, and I need to know what happened and whether it will happen again on the next nightly run. The evidence is in ../ops-incident (incident_note.txt describes what people saw), and lotus-ops is the code that ran. Read only, in both folders, and name the file behind every claim. Keep what the evidence shows apart from what it only suggests. Give me a timeline with a source for each line, the root cause, the evidence for and against each explanation in the note, whether it happens again on the next run, and one question you couldn't answer from here.
```

## Prompt 3a

Same session, still **Plan**.

```
Using the same evidence, is there anything here that will become the next incident, even though it didn't cause this one? Still read only. Tell me what it is, when it happens and the evidence, and show your arithmetic.
```

## Optional

For anyone who finishes early. Not numbered: nobody waits for them.

```
Write a one-page incident report for the duty manager, in plain words, from what you found. Put it in your answer, not in a file.
```
