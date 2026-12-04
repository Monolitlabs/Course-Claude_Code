Connect: the guest helpdesk, as an MCP server
=============================================

Everything here is fictional. The resorts' guest helpdesk, 49 tickets opened from 1 to 17 December 2026,
with no guest names, and a small read-only MCP server over it called guest-helpdesk.

server.py          The server: four read-only tools, search_tickets, get_ticket, count_tickets and list_categories.
helpdesk_core.py   The queries behind the tools, standard library only.
data               guest_tickets.csv, the helpdesk's tickets.

It needs Python 3.10 or later and the MCP Python SDK. Install the SDK once, before the session, in a terminal:

    python -m pip install mcp

On some machines the command is python3, or py on Windows. Check it with

    python -c "from mcp.server import MCPServer"

which prints nothing when it works.

Do not add this folder to the lotus-ops environment. Prompt 3, in s2/3-connect.md on the branch prompt, connects the server
to lotus-ops by its path.
