# Session 1 · Onboard an unfamiliar repository

Prompts 1 to 3

Copy each prompt into the Claude desktop app, in order. Do not type it.
Each prompt says where to send it and which mode to use first. The facilitator runs the same prompt on the projector.

## Prompt 1

New session in the environment `lotus-ops`. Mode **Plan**. Allow the test command once.

```
I'm new to lotus-ops, our nightly rate and availability sync. Don't change anything yet. Explain what it does in five sentences and how a nightly run flows, file by file, citing file and line for every claim. Run the tests and show me the result. Tell me where the docs and the code disagree, and one assumption I should check myself.
```

## Prompt 2

Same session. Switch the mode to **Manual**: this prompt writes a file.

```
Now write a CLAUDE.md for this repository, so the whole team starts from what is true. Keep it short, under 40 lines, and put in only what you have checked here: the real test command, the rules from CONTRIBUTING.md, the files nobody may edit, and anything the README gets wrong. Commands and rules, not step-by-step procedures. Don't change any other file and stay on main. When it's done, commit CLAUDE.md on its own on main with the message "Add CLAUDE.md", and show me git status.
```

## Prompt 3

In the Claude app, **Whiteboards**, not the Code tab. Replace the part in brackets with Claude Code's answer about the flow.

```
Make a whiteboard called "Nightly rate sync" from this description of how our nightly run works, and use only what it says:

[paste Claude Code's answer about the flow]

I'd like boxes for cron, the PMS inbox, each module, the config files, the outbox and the two partners, arrows for the flow and the 02:00 schedule, and a red card at every point where a run can fail.
```

## Optional

For anyone who finishes early. Not numbered: nobody waits for them.

```
Add who owns each box to the whiteboard.
```
