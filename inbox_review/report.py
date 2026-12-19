"""Write the review pack. The pack is the deliverable. Nothing is emailed."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List


def write_reports(result: Dict[str, Any], output_dir: Path) -> Dict[str, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "thursday-review.json"
    md_path = output_dir / "thursday-review.md"

    json_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md_path.write_text(render_markdown(result), encoding="utf-8")
    return {"json": json_path, "markdown": md_path}


def render_markdown(result: Dict[str, Any]) -> str:
    counts = result["counts"]
    lines: List[str] = [
        "# Thursday inbox review",
        "",
        "Nothing in this pack was sent to a customer.",
        "",
        "- Messages: {0}".format(result["message_count"]),
        "- Ticket export: {0}".format(result["export_at"]),
        "- Draft for review: {0}".format(counts.get("draft_for_review", 0)),
        "- Hold for a person: {0}".format(counts.get("hold_for_human", 0)),
        "- Route elsewhere: {0}".format(counts.get("route_elsewhere", 0)),
        "",
        "The ticket export is a morning snapshot. A draft only restates fields from that export.",
        "",
    ]

    for item in result["messages"]:
        lines.extend(_render_message(item))

    return "\n".join(lines) + "\n"


def _render_message(item: Dict[str, Any]) -> List[str]:
    ticket = item.get("matched_ticket") or {}
    lines = [
        "## {0} — {1}".format(item["id"], item["disposition"]),
        "",
        "- Received: {0}".format(item["received"]),
        "- Subject: {0}".format(item["subject_redacted"]),
        "- Intent: {0}".format(item["intent"]),
        "- Ticket ids: {0}".format(", ".join(item["ticket_ids"]) or "none"),
        "- Unresolved refs: {0}".format(", ".join(item["unresolved_ticket_refs"]) or "none"),
        "- Matched ticket: {0}".format(ticket.get("ticket") or "none"),
        "- Reason: {0}".format(item["reason"]),
        "- Facts used: {0}".format("; ".join(item["facts_used"]) or "none"),
        "- Flags: {0}".format(", ".join(item["review_flags"]) or "none"),
        "- Redactions: {0}".format(", ".join(item["redactions"]) or "none"),
        "",
        "Redacted email:",
        "",
        item["body_redacted"],
        "",
    ]
    if item.get("draft_reply"):
        lines.extend(["Draft for review:", "", item["draft_reply"], ""])
    else:
        lines.extend(["Draft for review:", "", "No draft. A person needs to handle this.", ""])
    return lines


def count_dispositions(messages: List[Dict[str, Any]]) -> Dict[str, int]:
    return dict(Counter(item["disposition"] for item in messages))
