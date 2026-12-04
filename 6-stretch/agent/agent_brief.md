# Brief: a small agent with the Claude Agent SDK (sample)

The on-call developer wants one message at 07:00: what happened in last night's run, and whether anyone needs to do anything.

Design it first, then have Claude Code scaffold it. Running it needs API credits, so check with your lead before you do.

1. It reads `sync_runs.csv` from `2-service-health`. It changes nothing.
2. It answers three questions: did the run happen, did it read today's export, and did either partner need a retry.
3. It says plainly when something is missing. No run is not the same as a good run.
4. It has a spending limit, it logs what it did, and one named person owns it.

The SDK's smallest documented example, to start from:

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

async def main():
    options = ClaudeAgentOptions(allowed_tools=["Read", "Grep"])
    async for message in query(prompt="Summarize the README", options=options):
        print(message)

asyncio.run(main())
```

Two things to check in the SDK's documentation before you rely on this. `allowed_tools` approves those tools without asking, and it does not
stop Claude using others: to block a tool, use `disallowed_tools`.
The package is `claude-agent-sdk` and needs Python 3.10 or later.
