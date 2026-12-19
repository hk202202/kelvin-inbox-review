"""Exact ticket-id matching. Partial ids stay unresolved."""

from __future__ import annotations

import re
from typing import Dict, Iterable, List, Optional, Tuple

# Full service-ticket ids are SR plus exactly five digits.
# Separators may be a hyphen, a space, or nothing: SR-40133, SR 40133, sr40133.
FULL_TICKET_RE = re.compile(r"\bSR[-\s]?(\d{5})\b", re.IGNORECASE)

# A shorter SR number is incomplete. It must not be expanded to a nearby ticket.
PARTIAL_TICKET_RE = re.compile(r"\bSR[-\s]?(\d{1,4})\b", re.IGNORECASE)


def normalize_ticket_id(digits: str) -> str:
    return "SR-" + digits


def extract_ticket_refs(text: str) -> Tuple[List[str], List[str]]:
    """Return unique full ticket ids and unresolved partial refs, in order found."""
    full: List[str] = []
    for match in FULL_TICKET_RE.finditer(text):
        ticket_id = normalize_ticket_id(match.group(1))
        if ticket_id not in full:
            full.append(ticket_id)

    partial: List[str] = []
    for match in PARTIAL_TICKET_RE.finditer(text):
        ref = match.group(0)
        if ref not in partial:
            partial.append(ref)

    return full, partial


def index_tickets(tickets: Iterable[dict]) -> Dict[str, dict]:
    return {ticket["ticket"]: ticket for ticket in tickets}


def lookup_ticket(ticket_id: str, tickets_by_id: Dict[str, dict]) -> Optional[dict]:
    """Exact lookup only. Unknown ids return None."""
    return tickets_by_id.get(ticket_id)
