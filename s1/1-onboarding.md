# Session 1 · Onboard an unfamiliar repository

Prompts 0 to 1b

Copy each prompt into the Claude desktop app, in order. Do not type it.
Each prompt says where to send it and which mode to use first. The facilitator runs the same prompt on the projector.

## Prompt 0

**New session** in the environment `lotus-ops`. Mode **Plan**. Allow each command once. The path must end in `/lotus-ops`; if not, tell the facilitator.

```
Before we start, check where you're working, and don't change anything. Tell me the full path of the folder you're in, which git branch I'm on, and show me git status and git log --oneline. Then tell me whether you can see the folders ../tickets, ../ops-incident and ../team-setup.
```

## Prompt 1

Same session. Mode **Plan**. When Claude asks to run the tests, allow once.

```
I'm new to lotus-ops, our nightly rate and availability sync. Don't change anything yet. Explain what it does in five sentences and how a nightly run flows, file by file, citing file and line for every claim. Run the tests and show me the result. Tell me where the docs and the code disagree, and one assumption I should check myself.
```

## Prompt 1a

Same session. Switch the mode to **Manual**: this prompt writes a file.

```
Now write a CLAUDE.md for this repository, so the whole team starts from what is true. Keep it short, under 40 lines, and put in only what you have checked here: the real test command, the rules from CONTRIBUTING.md, the files nobody may edit, and anything the README gets wrong. Commands and rules, not step-by-step procedures. Don't change any other file and stay on main. When it's done, commit CLAUDE.md on its own on main with the message "Add CLAUDE.md", and show me git status.
```

## Prompt 1b

Same session, **Manual**.

```
Now draw the nightly run for people outside the team, who don't read Python. Write docs/architecture.md with a Mermaid flowchart: cron and the time it really runs, the PMS inbox, each module, the config files, the outbox and the two partners, with arrows for the flow. Use only what you checked in the code, not the README. Under the diagram, list every point where a run can fail, each with its file. Change no other file. Commit docs/architecture.md on main with the message "Add architecture diagram", and show me git status.
```
