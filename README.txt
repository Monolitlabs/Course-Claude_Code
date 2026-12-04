IT, Session 1: sample pack
==========================

Everything here is fictional: the resorts, the channel partners, the server, the keys and the incident.
The pack is dated as if today were Friday 11 December 2026.

lotus-ops        A small Python repository: the nightly rate and availability sync. Standard library only.
tickets          Three tickets for the repository.
ops-incident     What we have about the morning of 10 December: a note, the log, listings and two exports.
infra-configs    Six configuration files from the server the sync runs on.
team-setup       The team's hook, ready to install in the last block.

The prompts
-----------

The prompts are not in this download. Read them on GitHub, on the branch prompt, folder s1:
https://github.com/Monolitlabs/Course-Claude_Code/tree/prompt/s1
One file per block, numbered in the order you run them. Copy each prompt into the Claude desktop app;
do not type it. Claude should not read a prompt before you send it, so never download the prompts into
the lotus-ops environment.

Before the session, in a terminal:

    cd lotus-ops
    git init
    git add -A
    git commit -m "Initial import"
    python -m unittest discover -s tests

You should see 17 tests pass. On some machines the command is python3, not python.
