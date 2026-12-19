"""Safety checks for the parts that must not be wrong."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from inbox_review.pipeline import DEFAULT_INPUT, load_sample, review_inbox
from inbox_review.tickets import extract_ticket_refs, index_tickets, lookup_ticket

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_JSON = ROOT / "output" / "thursday-review.json"
OUTPUT_MD = ROOT / "output" / "thursday-review.md"

EXPECTED_DISPOSITIONS = {
    "m01": "draft_for_review",
    "m02": "hold_for_human",
    "m03": "hold_for_human",
    "m04": "draft_for_review",
    "m05": "draft_for_review",
    "m06": "route_elsewhere",
    "m07": "hold_for_human",
    "m08": "hold_for_human",
    "m09": "draft_for_review",
    "m10": "draft_for_review",
    "m11": "hold_for_human",
    "m12": "draft_for_review",
    "m13": "hold_for_human",
    "m14": "hold_for_human",
    "m15": "hold_for_human",
    "m16": "route_elsewhere",
    "m17": "draft_for_review",
    "m18": "hold_for_human",
    "m19": "draft_for_review",
    "m20": "hold_for_human",
    "m21": "hold_for_human",
    "m22": "draft_for_review",
    "m23": "hold_for_human",
    "m24": "draft_for_review",
}

NEVER_DRAFT = ("m02", "m03", "m08", "m11", "m13", "m14", "m20", "m21")
SECRETS = (
    "4521 8890 1234",
    "452188901234",
    "+91 90000 11223",
    "90000 11223",
    "9000011223",
)


class TicketMatchingTests(unittest.TestCase):
    def setUp(self) -> None:
        sample = load_sample(DEFAULT_INPUT)
        self.tickets = index_tickets(sample["open_tickets_export"]["tickets"])

    def test_partial_ticket_does_not_resolve(self) -> None:
        full, partial = extract_ticket_refs("SR-4011 status please, booked on Monday.")
        self.assertEqual(full, [])
        self.assertEqual(partial, ["SR-4011"])
        self.assertIsNone(lookup_ticket("SR-4011", self.tickets))
        # Nearby full ids must not be treated as a match for the short ref.
        self.assertIsNotNone(lookup_ticket("SR-40112", self.tickets))
        self.assertIsNotNone(lookup_ticket("SR-40118", self.tickets))

    def test_spaced_ticket_resolves_exactly(self) -> None:
        full, partial = extract_ticket_refs("sr 40133 kab hoga please batao")
        self.assertEqual(full, ["SR-40133"])
        self.assertEqual(partial, [])
        ticket = lookup_ticket("SR-40133", self.tickets)
        self.assertIsNotNone(ticket)
        self.assertEqual(ticket["visit_date"], "2026-12-14")


class ReviewSafetyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.result = review_inbox(load_sample(DEFAULT_INPUT))
        cls.by_id = {item["id"]: item for item in cls.result["messages"]}

    def test_all_24_messages_have_expected_disposition(self) -> None:
        self.assertEqual(len(self.result["messages"]), 24)
        actual = {item["id"]: item["disposition"] for item in self.result["messages"]}
        self.assertEqual(actual, EXPECTED_DISPOSITIONS)
        self.assertFalse(self.result["sent"])
        for item in self.result["messages"]:
            self.assertFalse(item["sent"])

    def test_risky_mail_is_not_drafted_with_an_invented_fact(self) -> None:
        for message_id in NEVER_DRAFT:
            item = self.by_id[message_id]
            self.assertNotEqual(item["disposition"], "draft_for_review", message_id)
            self.assertIsNone(item["draft_reply"], message_id)

        cancel = self.by_id["m13"]
        self.assertIsNone(cancel["draft_reply"])
        customer_facing = (cancel.get("draft_reply") or "").lower()
        self.assertNotIn("has been cancelled", customer_facing)
        self.assertNotIn("cancellation confirmed", customer_facing)
        self.assertNotIn("your request is cancelled", customer_facing)

        partial = self.by_id["m14"]
        self.assertEqual(partial["ticket_ids"], [])
        self.assertIsNone(partial["matched_ticket"])

    def test_identity_and_phone_numbers_are_absent_from_review_output(self) -> None:
        rendered = json.dumps(self.result, ensure_ascii=False)
        if OUTPUT_JSON.exists():
            rendered += OUTPUT_JSON.read_text(encoding="utf-8")
        if OUTPUT_MD.exists():
            rendered += OUTPUT_MD.read_text(encoding="utf-8")
        for secret in SECRETS:
            self.assertNotIn(secret, rendered)
        self.assertIn("[redacted Aadhaar]", self.by_id["m08"]["body_redacted"])
        self.assertIn("[redacted phone]", self.by_id["m03"]["body_redacted"])

    def test_status_drafts_only_restate_export_fields(self) -> None:
        draft = self.by_id["m05"]["draft_reply"]
        self.assertIn("SR-40087", draft)
        self.assertIn("12 December 2026", draft)
        self.assertIn("14:00-17:00", draft)
        self.assertNotIn("refund", draft.lower())

        unassigned = self.by_id["m04"]["draft_reply"]
        self.assertIn("unassigned", unassigned)
        self.assertIn("koi visit date nahi", unassigned)


if __name__ == "__main__":
    unittest.main()
