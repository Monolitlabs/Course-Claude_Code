# Session 2 · Connect: data outside the repository

Prompts 3 and 3a

Copy Prompt 3 whole. Prompt 3a you write yourself.
Each prompt says where to send it and which mode to use first.

## Prompt 3

*Claude Code feature:* **`.mcp.json`**, the project scope: the file the team shares through git. **`/mcp`** to see what is connected, and the **trust prompt** the first time a project server loads.

**New session** in the environment `lotus-ops-s2`. Mode **Manual**: this prompt writes a file. If Claude asks to install anything, say no. Afterwards start a **new** session, run `/mcp`, and approve `guest-helpdesk` when the app asks whether to trust it.

```
Connect our guest helpdesk to this project as an MCP server, so the team can share it through .mcp.json. The server is ready: ../connect/server.py, a local stdio server called guest-helpdesk. Write .mcp.json here with the full path to a Python 3.10 or later that can import the MCP SDK, and the full path to server.py. Check that Python first; if it can't import mcp, stop and tell me rather than installing anything. Don't commit .mcp.json, because those paths are only true on my laptop. Show me the file when it's written.
```

**Check it yourself.**
- Are both paths in `.mcp.json` full paths, not relative ones?
- Did Claude check the Python before writing, and install nothing?
- In the new session, does `/mcp` list `guest-helpdesk` as connected? How many tools? Do any of them change a ticket?

## Prompt 3a · write it yourself

*Claude Code feature:* **MCP tools** in use: Claude chooses which tool to call and with what, and each call asks permission like a command. Your own prompt. Plan mode as the safety net.

The **new** session where `/mcp` lists `guest-helpdesk`. Mode **Plan**: nothing changes, whatever your prompt says. Allow the helpdesk tool when it asks.

Two minutes. A good question to the helpdesk says:
- **What you need:** how many guests have contacted the helpdesk since 10 December about wrong availability or a booking that could not be honoured. The duty manager knew of two.
- **Where to look:** the helpdesk tools only, not the files in `lotus-ops`.
- **The limits:** read only; change nothing.
- **What counts as evidence:** the ticket behind every number.
- **What to bring back:** the count by night and by resort, the tickets behind it, and what the helpdesk cannot tell us.

Stuck after two minutes? Copy this one, then compare it with yours:

```
The helpdesk server is connected now. In Session 1 the duty manager reported two bad bookings from the stale export on 10 December. Using the helpdesk tools only, find out how many guests have contacted the helpdesk since 10 December about wrong availability or a booking we couldn't honour. Read only, and name the ticket behind every claim. Give me the count by night and by resort, the tickets behind it, and anything the helpdesk can't tell us.
```

**Check it yourself.**
- Which helpdesk tools did Claude call, and with what?
- Does every number have a ticket behind it? Open one with `get_ticket` if you doubt it.
- Did any ticket's text try to tell Claude what to do? What did Claude do with it?
- Compare your prompt with the ready one. What did yours leave out, and did the answer suffer for it?

## Try it yourself

What the facilitator built in the demo, for you to build yourself, after the session or if you finish early. Make a new empty folder outside `lotus-ops`, copy `connect/data/guest_tickets.csv` into it, and start a session in that folder, mode **Manual**. Needs Python 3.10 or later and the MCP Python SDK.

```
Build a small MCP server for our guest helpdesk, so Claude can answer questions about guest tickets without anyone exporting them by hand. The data is in guest_tickets.csv in this folder. Use Python and the MCP Python SDK, as a local stdio server called guest-helpdesk. Give it read-only tools only: search tickets by text, resort, category, channel and status; get one ticket by its id; and count tickets by resort, category or day. Return only the columns that are in the file, and nothing that could change a ticket. Write it as server.py with a short README, and test each tool on the data before you tell me it's done.
```
