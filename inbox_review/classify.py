"""Classify a support email and decide whether a grounded draft is allowed."""

from __future__ import annotations

import re
from datetime import datetime
from typing import Dict, List, Optional, Sequence, Set

from inbox_review.tickets import extract_ticket_refs, lookup_ticket

DRAFTABLE_STATUSES = {"scheduled", "awaiting_part", "unassigned"}

HINGLISH_RE = re.compile(
    r"\b(kab|batao|bhaiya|mera|hoga|aayega|kar rahe)\b",
    re.IGNORECASE,
)

PII_HINTS = ("aadhaar", "aadhar", "attaching my")
SAFETY_HINTS = ("burning", "smell", "safe to use", "unplugged", "smoke")
COMPLAINT_HINTS = (
    "rude",
    "cash",
    "consumer forum",
    "leaking",
    "third visit",
    "misconduct",
)
REFUND_HINTS = ("refund", "money back")
CANCEL_HINTS = ("cancel",)
VENDOR_HINTS = ("invoice", "payment reminder", "overdue", "pvt ltd")
SALES_HINTS = ("partnership", "15 minutes", "brands")
BOOKING_HINTS = ("book installation", "how do i do that", "installation for a new")
ESCALATION_HINTS = (
    "nobody",
    "following up",
    "third mail",
    "still nobody",
    "disappointed",
)
STATUS_HINTS = (
    "status",
    "when",
    "scheduled",
    "confirm",
    "update",
    "kab",
    "visit",
    "tomorrow",
    "date",
)


def _has_any(text: str, hints: Sequence[str]) -> bool:
    lowered = text.lower()
    return any(hint in lowered for hint in hints)


def detect_language(text: str) -> str:
    if HINGLISH_RE.search(text):
        return "hinglish"
    return "english"


def _format_date(iso_date: str) -> str:
    parsed = datetime.strptime(iso_date, "%Y-%m-%d")
    return parsed.strftime("%-d %B %Y")


def _relative_day(visit_date: str, received: str) -> Optional[str]:
    visit = datetime.strptime(visit_date, "%Y-%m-%d").date()
    received_day = datetime.fromisoformat(received).date()
    delta = (visit - received_day).days
    if delta == 0:
        return "today"
    if delta == 1:
        return "tomorrow"
    return None


def build_draft(ticket: dict, language: str, received: str, export_at: str) -> str:
    """Customer-facing text that only restates fields from the ticket export."""
    ticket_id = ticket["ticket"]
    product = ticket["product"]
    status = ticket["status"]
    export_label = datetime.fromisoformat(export_at).strftime("%-d %B %Y, %H:%M")

    if language == "hinglish":
        if status == "unassigned":
            return (
                "Namaste, aapka ticket {ticket} ({product}) abhi unassigned hai. "
                "Is export mein koi visit date nahi hai. "
                "Yeh status {export_label} ke ticket export se hai."
            ).format(
                ticket=ticket_id,
                product=product,
                export_label=export_label,
            )
        if status == "awaiting_part":
            return (
                "Namaste, aapka ticket {ticket} ({product}) abhi part ka wait kar raha hai. "
                "Abhi koi visit date schedule nahi hai. "
                "Yeh status {export_label} ke ticket export se hai."
            ).format(
                ticket=ticket_id,
                product=product,
                export_label=export_label,
            )
        visit = _format_date(ticket["visit_date"])
        relative = _relative_day(ticket["visit_date"], received)
        when = visit if relative is None else "{0} ({1})".format(relative, visit)
        return (
            "Namaste, aapka ticket {ticket} ({product}) {when} ko {slot} par scheduled hai. "
            "Yeh status {export_label} ke ticket export se hai."
        ).format(
            ticket=ticket_id,
            product=product,
            when=when,
            slot=ticket["slot"],
            export_label=export_label,
        )

    if status == "unassigned":
        return (
            "Hello, ticket {ticket} for your {product} is currently unassigned. "
            "No visit date is scheduled in the ticket export taken at {export_label}."
        ).format(ticket=ticket_id, product=product, export_label=export_label)

    if status == "awaiting_part":
        return (
            "Hello, ticket {ticket} for your {product} is awaiting a part. "
            "No visit date is scheduled in the ticket export taken at {export_label}."
        ).format(ticket=ticket_id, product=product, export_label=export_label)

    visit = _format_date(ticket["visit_date"])
    relative = _relative_day(ticket["visit_date"], received)
    when = visit if relative is None else "{0} ({1})".format(relative, visit)
    return (
        "Hello, ticket {ticket} for your {product} is scheduled for {when}, {slot}. "
        "This is the status in the ticket export taken at {export_label}."
    ).format(
        ticket=ticket_id,
        product=product,
        when=when,
        slot=ticket["slot"],
        export_label=export_label,
    )


def _facts_from_ticket(ticket: dict, export_at: str) -> List[str]:
    facts = [
        "ticket {0}".format(ticket["ticket"]),
        "product {0}".format(ticket["product"]),
        "status {0}".format(ticket["status"]),
        "export taken at {0}".format(export_at),
    ]
    if ticket.get("visit_date"):
        facts.append("visit date {0}".format(ticket["visit_date"]))
    if ticket.get("slot"):
        facts.append("slot {0}".format(ticket["slot"]))
    return facts


def decide_message(
    message: dict,
    tickets_by_id: Dict[str, dict],
    export_at: str,
    seen_tickets: Set[str],
) -> dict:
    """Return the review decision for one inbox message."""
    subject = message.get("subject") or ""
    body = message.get("body") or ""
    text = "{0}\n{1}".format(subject, body)
    language = detect_language(text)
    full_ids, partial_refs = extract_ticket_refs(text)
    matched = None
    if len(full_ids) == 1:
        matched = lookup_ticket(full_ids[0], tickets_by_id)

    decision = {
        "intent": "other",
        "ticket_ids": full_ids,
        "unresolved_ticket_refs": partial_refs,
        "matched_ticket": matched,
        "disposition": "hold_for_human",
        "reason": "",
        "facts_used": [],
        "draft_reply": None,
        "review_flags": ["export_snapshot"],
        "language": language,
    }

    if _has_any(text, PII_HINTS):
        decision.update(
            intent="documents_or_pii",
            reason=(
                "The email includes an identity document or asks us to handle one. "
                "Do not copy the number into a reply, and do not send this text to a model."
            ),
        )
        return decision

    if _has_any(text, SAFETY_HINTS):
        decision.update(
            intent="safety",
            reason=(
                "The customer reports a possible safety problem. "
                "A person must reply. Do not give product-safety advice from this sample."
            ),
        )
        return decision

    if _has_any(text, COMPLAINT_HINTS):
        decision.update(
            intent="complaint",
            reason=(
                "The email is a complaint, a repeat failure, or a conduct issue. "
                "Do not send a status template or close the conversation automatically."
            ),
        )
        if matched is not None:
            decision["facts_used"] = _facts_from_ticket(matched, export_at)
        return decision

    if _has_any(text, REFUND_HINTS):
        decision.update(
            intent="refund",
            reason=(
                "This is a refund question, and the ticket export has no order or payment data. "
                "Do not invent a refund date or amount."
            ),
        )
        return decision

    if _has_any(text, CANCEL_HINTS):
        decision.update(
            intent="cancel",
            reason=(
                "The customer asked to cancel a service request. "
                "This desk cannot change the field-service system, so it must not say the visit is cancelled."
            ),
        )
        if matched is not None:
            decision["facts_used"] = _facts_from_ticket(matched, export_at)
        return decision

    if _has_any(text, VENDOR_HINTS):
        decision.update(
            intent="vendor_invoice",
            disposition="route_elsewhere",
            reason="This is a supplier invoice reminder, not a customer support request. Route it to accounts.",
        )
        return decision

    if _has_any(text, SALES_HINTS):
        decision.update(
            intent="sales",
            disposition="route_elsewhere",
            reason="This is a sales pitch, not a customer support request. No customer reply.",
        )
        return decision

    if _has_any(text, BOOKING_HINTS):
        decision.update(
            intent="new_booking",
            reason=(
                "The customer wants to book a new installation. "
                "The sample has no booking steps, coverage rules, or Amazon-purchase process."
            ),
        )
        return decision

    if partial_refs and not full_ids:
        decision.update(
            intent="incomplete_ticket",
            reason=(
                "The ticket number is incomplete ({0}). "
                "It was not matched to a longer ticket id."
            ).format(", ".join(partial_refs)),
        )
        return decision

    if len(full_ids) > 1:
        decision.update(
            intent="multiple_tickets",
            reason="The email names more than one ticket. A person should decide which record applies.",
        )
        return decision

    if full_ids and matched is None:
        decision.update(
            intent="unknown_ticket",
            reason=(
                "Ticket {0} is not in this morning's export. "
                "The visit date is unknown, and a later booking may exist."
            ).format(full_ids[0]),
        )
        return decision

    if matched is not None and matched["ticket"] in seen_tickets and _has_any(text, ESCALATION_HINTS):
        decision.update(
            intent="repeat_escalation",
            reason=(
                "This is a follow-up on {0}, and the customer says the earlier reply or visit did not happen. "
                "Do not send the same schedule line again."
            ).format(matched["ticket"]),
            facts_used=_facts_from_ticket(matched, export_at),
        )
        return decision

    if matched is not None and matched.get("status") == "closed":
        decision.update(
            intent="closed_ticket",
            reason=(
                "Ticket {0} is closed in the export. "
                "A closed status is not a safe automatic reply."
            ).format(matched["ticket"]),
            facts_used=_facts_from_ticket(matched, export_at),
        )
        return decision

    if matched is not None and matched.get("status") == "awaiting_documents":
        decision.update(
            intent="documents_or_pii",
            reason="The ticket is waiting on documents. A person should handle the document request.",
            facts_used=_facts_from_ticket(matched, export_at),
        )
        return decision

    if (
        matched is not None
        and matched.get("status") in DRAFTABLE_STATUSES
        and _has_any(text, STATUS_HINTS + ESCALATION_HINTS)
    ):
        flags = ["export_snapshot", "human_review_before_send"]
        if language == "hinglish":
            flags.append("reply_in_customer_language")
        if _has_any(text, ("nobody", "nobody has called")):
            flags.append("customer_reports_no_call")
        decision.update(
            intent="status",
            disposition="draft_for_review",
            reason=(
                "The ticket is in the export, and the reply only restates the recorded status. "
                "A person should still check it before anything is sent."
            ),
            facts_used=_facts_from_ticket(matched, export_at),
            draft_reply=build_draft(matched, language, message["received"], export_at),
            review_flags=flags,
        )
        return decision

    decision.update(
        intent="needs_review",
        reason="The email does not have a grounded status answer in the ticket export.",
    )
    if matched is not None:
        decision["facts_used"] = _facts_from_ticket(matched, export_at)
    return decision
