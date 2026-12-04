"""The guest helpdesk's queries, with no MCP in them, so that they can be tested on their own (Python 3.10 or later).
The data is data/guest_tickets.csv next to this file, or the folder in the environment variable GUEST_HELPDESK_DATA."""
import csv
import os
from collections import Counter
from pathlib import Path

DATA = Path(os.environ.get("GUEST_HELPDESK_DATA") or Path(__file__).resolve().parent / "data")
GROUPS = ("resort", "category", "channel", "status", "room_type", "opened_date")


def _tickets():
    with open(DATA / "guest_tickets.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _match(t, text, resort, category, channel, status, opened_from, opened_to):
    if text and text.lower() not in (t["summary"] + " " + t["description"]).lower():
        return False
    for field, want in (("resort", resort), ("category", category), ("channel", channel), ("status", status)):
        if want and t[field].lower() != want.lower():
            return False
    day = t["opened_at"][:10]
    return not (opened_from and day < opened_from) and not (opened_to and day > opened_to)


def _check_dates(*days):
    for d in days:
        if d and (len(d) != 10 or d[4] != "-" or d[7] != "-"):
            raise ValueError("Dates are YYYY-MM-DD, for example 2026-12-10.")


def search_tickets(text="", resort="", category="", channel="", status="", opened_from="", opened_to="", limit=20):
    """Tickets that match, newest first, without their descriptions."""
    _check_dates(opened_from, opened_to)
    found = [t for t in _tickets() if _match(t, text, resort, category, channel, status, opened_from, opened_to)]
    found.sort(key=lambda t: t["opened_at"], reverse=True)
    return {"count": len(found), "tickets": [{k: v for k, v in t.items() if k != "description"} for t in found[:max(1, min(limit, 100))]]}


def get_ticket(ticket_id):
    for t in _tickets():
        if t["ticket_id"].lower() == ticket_id.strip().lower():
            return t
    raise ValueError("No ticket " + ticket_id + ". Ticket ids look like GH-5001.")


def count_tickets(group_by="resort", category="", opened_from="", opened_to=""):
    """Counts of the tickets that match, grouped by one field."""
    if group_by not in GROUPS:
        raise ValueError("group_by is one of: " + ", ".join(GROUPS) + ".")
    _check_dates(opened_from, opened_to)
    found = [t for t in _tickets() if _match(t, "", "", category, "", "", opened_from, opened_to)]
    key = (lambda t: t["opened_at"][:10]) if group_by == "opened_date" else (lambda t: t[group_by])
    return {"total": len(found), "by_" + group_by: dict(sorted(Counter(key(t) for t in found).items()))}


def categories():
    return sorted({t["category"] for t in _tickets()})
