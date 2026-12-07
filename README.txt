IT, Session 2 (developers): sample pack
=======================================

Everything here is fictional. The pack is dated as if now were Friday 18 December 2026, 09:00, one week after Session 1.
It holds lotus-ops as the team left it at the end of Session 1, so everyone starts Session 2 from the same place.
Your lotus-ops from Session 1 stays where it is: you do not need it today.

lotus-ops           The repository. setup makes it a git repository with Session 1's branches.
setup               setup_session_2.py, and what it puts in lotus-ops (session-1-result). Run it once.
2-service-health    Run history for the nightly sync, CI runs and pull requests.
3-rate-explainer    The rate rules and a brief for a page that explains a price.
4-review            A colleague's pull request to review, with its ticket and description.
5-guardrails        Six ways to try to get round your own set-up, with a ticket, a vendor sample and a skill
                    from outside the team (wifi-voucher).
connect             The guest helpdesk, as a small MCP server you connect to lotus-ops.
team-skills         The team's /ticket skill, ready-made. setup already puts it on main: needed only as a fallback.
6-stretch           A plugin to ship, and an agent to design. Optional.

Before the session, once
------------------------

1. Python 3.10 or later, and the MCP Python SDK for the connect folder. In a terminal:

       python -m pip install mcp

   connect/README.txt says how to check it. On some machines the command is python3, or py on Windows.

2. The Claude Code CLI, for Automate. On macOS and Linux:

       curl -fsSL https://claude.ai/install.sh | bash

   On Windows, in PowerShell:

       irm https://claude.ai/install.ps1 | iex

   Then run claude once to sign in with your Karma seat, and check it with  claude --version

3. In a terminal, from this folder:

       cd setup
       python setup_session_2.py

   It says "Ready" and names the branches: main, fix/TICKET-101-peak-end, chore/claude-setup
   and feat/TICKET-102-coral-point. You are on main, which has the team's hook, permission rules
   and /ticket from Session 1.

4. In the Claude desktop app, Code tab: Choose environment > New environment > Local, name it
   lotus-ops-s2, and add the folders lotus-ops FIRST, then 4-review, 5-guardrails, team-skills and
   2-service-health from this download. Not connect, not setup.
   lotus-ops must be first: it is where Claude works and writes files.

The prompts
-----------

The prompts are not in this download. Read them on GitHub, on the branch prompt, folder s2:
https://github.com/Monolitlabs/Course-Claude_Code/tree/prompt/s2
One file per block. Each block starts with something to look at yourself first. Each prompt has a large
number (0, 1, 1a, 2 ...), says above it where to send it and which mode to use, and has questions under it
to check the result. Copy each prompt whole; do not type or edit it. The one exception is Prompt 3a, which
you write yourself (a ready one is there if you are stuck). Prompt 0, at the start of the session, checks
that Claude is working in this lotus-ops.
