IT, Session 1: sample pack
==========================

Everything here is fictional: the resorts, the channel partners, the server, the keys and the incident.
The pack is dated as if today were Friday 11 December 2026.

lotus-ops        A small Python repository: the nightly rate and availability sync. Standard library only.
tickets          Three tickets for the repository: requests from the business.
ops-incident     What we have about the morning of 10 December: a note, the log, listings and two exports.
infra-configs    Six configuration files from the server the sync runs on.
team-setup       The team's hook, ready to install in the last block.
setup            setup_session_1.py: run it once before the session.

Before the session, once
------------------------

1. In a terminal, from this folder (the one that holds lotus-ops and setup):

       python setup/setup_session_1.py

   On some machines the command is python3, or py on Windows. It checks git and Python, makes lotus-ops
   a git repository on main with one commit, runs the tests (17 pass) and ends with READY.

2. In the Claude desktop app, Code tab: Choose environment > New environment > Local, name it lotus-ops,
   and add the folders lotus-ops FIRST, then tickets, ops-incident and team-setup. Not setup.
   lotus-ops must be first: it is where Claude works and writes files.

3. Send the facilitator the two last lines the set-up printed (Tests ... and READY ...).

The prompts
-----------

The prompts are not in this download. Read them on GitHub, on the branch prompt, folder s1:
https://github.com/Monolitlabs/Course-Claude_Code/tree/prompt/s1
One file per block. Each block starts with something to look at yourself first. Each prompt has a large
number (0, 1, 1a, 2 ...), says above it where to send it and which mode to use, and has questions under it
to check the result. Copy each prompt whole into the Claude desktop app; do not type or edit it. The one
exception is Prompt 3, which you write yourself (a ready one is there if you are stuck).
Never download the prompts into the lotus-ops environment: Claude should not read a prompt before you send it.
