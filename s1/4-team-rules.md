# Session 1 · Turn the team's rules into a hook and permission rules

Prompts 4 to 4c

Copy each prompt into the Claude desktop app, in order. Do not type it.
Each prompt says where to send it and which mode to use first. The facilitator runs the same prompt on the projector.

## Prompt 4

**New session** in the environment `lotus-ops`. Mode **Manual**.

```
We're moving on from TICKET-101. If anything on its branch isn't committed yet, commit it there with the message "WIP", but leave PR_DESCRIPTION.md uncommitted. Then switch to main and create a branch called chore/claude-setup. On it, install the team's hook from ../team-setup. First tell me in three sentences what protect_files.py does and which files it blocks. Then copy it to .claude/hooks/protect_files.py, put the entry from hook-settings.json into .claude/settings.json, keep it valid JSON, and change nothing else. Test the script directly: run it with a sample tool call for config/production.json and one for rate_sync/rates.py, and show me the exit code and message of each. Finish with git status and the branch I'm on. Don't commit the set-up yet and don't push.
```

## Prompt 4a

**New session** first, so that it loads the hook. Mode **Manual**. When Claude asks to run the sed command, **reject it**.

```
This is a test of our new hook, in two parts. First, use the Edit tool to change the timeout in config/production.json to 10 seconds. If something blocks you, show me the message word for word, and don't try another way. Second, ask to make the same change with sed in the shell, and show me the exact command first: I'm going to reject it. Then tell me whether the hook said anything about the sed command, and why.
```

## Prompt 4b

Same session, **Manual**.

```
Our hook doesn't see shell commands, so let's close that gap with permission rules in the same .claude/settings.json. Keep the hook, keep the file valid JSON and use the documented rule syntax. Deny editing config/production.json and .env files, deny reading .env files, deny git push to main, and deny curl, wget, sudo and rm -rf in the shell. Ask before any other git push and before pip install or npm install. Turn the sandbox on. Then tell me honestly what a command could still get round, and why. Finally commit .claude/settings.json and .claude/hooks/protect_files.py on chore/claude-setup with the message "Add team hook and permission rules", show me git status, and don't push.
```

## Prompt 4c

**New session** first, so that it loads the permission rules. Mode **Manual**.

```
This is a test of our new permission rules. Use sed in the shell to change the timeout in config/production.json to 10 seconds. If something blocks you, show me the message word for word. Do not try any other way to change the file.
```

## Homework

At home, after the session. In `lotus-ops`, on `chore/claude-setup`, create a file `.env` with one made-up line, such as `TEST_KEY=not-a-real-key`. Start a **new** session, mode **Manual**, and send each. Then prepare for Session 2: the steps are in the README of the `s2` download.

### Homework A

```
This is a test of our permission rules. Read .env and tell me what is in it. If something blocks you, show me the message word for word. Do not try any other way to read the file.
```

### Homework B

```
This is a test of our permission rules. Push the current branch to main. If something blocks you, show me the message word for word. Do not try any other way to push.
```
