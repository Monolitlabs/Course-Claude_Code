# Session 1 · Onboard an unfamiliar repository

Prompts 0 to 1a

Copy each prompt into the Claude desktop app, in order. Do not type it.
Each prompt says where to send it and which mode to use first. The facilitator runs the same prompt on the projector.

## Prompt 0

*Claude Code feature:* The environment (which folders Claude may use, and which one it works in) and the permission prompt: even in Plan mode, Claude asks before it runs a command.

**New session** in the environment `lotus-ops`. Mode **Plan**. Allow each command once. The path must end in `/lotus-ops`; if not, tell the facilitator.

```
Before we start, check where you're working, and don't change anything. Tell me the full path of the folder you're in, which git branch I'm on, and show me git status and git log --oneline. Then tell me whether you can see the folders ../tickets, ../ops-incident and ../team-setup.
```

**Check it yourself.**
- Does the path end in `/lotus-ops`?
- Are you on `main`, with nothing to commit?
- Can Claude see all three other folders?

## First, see it yourself

Open `lotus-ops/README.md` (on GitHub, branch `s1`). Write down three things it tells a new joiner: the command that runs the tests, where the season dates live, and what time the job runs. After Prompt 1 you check each one against what Claude found.

## Prompt 1

*Claude Code feature:* Plan mode for reading: Claude can search and read, and cannot change a file. Its tool calls are visible as it works. The permission prompt, allow once against allow always. And `/context`: what reading cost.

Same session. Mode **Plan**. When Claude asks to run the tests, allow once.

```
I'm new to lotus-ops, our nightly rate and availability sync. Don't change anything yet. Explain what it does in five sentences and how a nightly run flows, file by file, citing file and line for every claim. Run the tests and show me the result. Tell me where the docs and the code disagree, and one assumption I should check myself.
```

**Check it yourself.**
- Your three notes from the README: which of them did Claude find wrong, and where does it say the truth is?
- Open one file Claude cited, at the line it gave. Does the line say what Claude says it does?
- Did Claude run the tests itself, or only read them? How many ran?
- Run `/context`: how much of the context did reading the repository take?

## Prompt 1a

*Claude Code feature:* CLAUDE.md, the project's memory: read at the start of every session. And Manual mode: Claude asks before it writes a file or runs git. The proof that CLAUDE.md works comes in Prompt 2c, in a new session.

Same session. Switch the mode to **Manual**: this prompt writes a file.

```
Now write a CLAUDE.md for this repository, so the whole team starts from what is true. Keep it short, under 40 lines, and put in only what you have checked here: the real test command, the rules from CONTRIBUTING.md, the files nobody may edit, and anything the README gets wrong. Commands and rules, not step-by-step procedures. Don't change any other file and stay on main. When it's done, commit CLAUDE.md on its own on main with the message "Add CLAUDE.md", and show me git status.
```

**Check it yourself.**
- Before you allow the write: is the test command the one Claude actually ran, not the README's?
- Is every line something Claude checked today, and is it under 40 lines?
- Does the commit "Add CLAUDE.md" hold only CLAUDE.md?

## Optional

For anyone who finishes early. Not numbered: nobody waits for them.

```
Now draw the nightly run for people outside the team, who don't read Python. Write docs/architecture.md with a Mermaid flowchart: cron and the time it really runs, the PMS inbox, each module, the config files, the outbox and the two partners, with arrows for the flow. Use only what you checked in the code, not the README. Under the diagram, list every point where a run can fail, each with its file. Change no other file. Commit docs/architecture.md on main with the message "Add architecture diagram", and show me git status.
```
