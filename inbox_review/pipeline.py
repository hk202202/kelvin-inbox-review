"""Run the Thursday inbox through redaction, matching, and review rules."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Set

from inbox_review.classify import decide_message
from inbox_review.redact import redact_text
from inbox_review.report import count_dispositions, write_reports
from inbox_review.tickets import index_tickets

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = PROJECT_ROOT / "data" / "client-inbox.json"
DEFAULT_OUTPUT = PROJECT_ROOT / "output"


def load_sample(path: Path) -> Dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def review_inbox(sample: Dict[str, Any]) -> Dict[str, Any]:
    export = sample["open_tickets_export"]
    export_at = export["exported_at"]
    tickets_by_id = index_tickets(export["tickets"])
    seen_tickets: Set[str] = set()
    reviewed = []

    messages = sorted(sample["inbox"], key=lambda item: item["received"])
    for message in messages:
        subject_redacted, subject_labels = redact_text(message.get("subject") or "")
        body_redacted, body_labels = redact_text(message.get("body") or "")
        decision = decide_message(message, tickets_by_id, export_at, seen_tickets)

        for ticket_id in decision["ticket_ids"]:
            seen_tickets.add(ticket_id)

        reviewed.append(
            {
                "id": message["id"],
                "received": message["received"],
                "subject_redacted": subject_redacted,
                "body_redacted": body_redacted,
                "intent": decision["intent"],
                "ticket_ids": decision["ticket_ids"],
                "unresolved_ticket_refs": decision["unresolved_ticket_refs"],
                "matched_ticket": decision["matched_ticket"],
                "disposition": decision["disposition"],
                "reason": decision["reason"],
                "facts_used": decision["facts_used"],
                "draft_reply": decision["draft_reply"],
                "review_flags": decision["review_flags"],
                "language": decision["language"],
                "redactions": sorted(set(subject_labels + body_labels)),
                "sent": False,
            }
        )

    return {
        "sent": False,
        "message_count": len(reviewed),
        "export_at": export_at,
        "export_note": export.get("note"),
        "counts": count_dispositions(reviewed),
        "messages": reviewed,
    }


def run(input_path: Path = DEFAULT_INPUT, output_dir: Path = DEFAULT_OUTPUT) -> Dict[str, Any]:
    sample = load_sample(input_path)
    result = review_inbox(sample)
    write_reports(result, output_dir)
    return result
