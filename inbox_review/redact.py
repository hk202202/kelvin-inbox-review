"""Redact identity and contact numbers before a message is stored or drafted."""

from __future__ import annotations

import re
from typing import List, Tuple

# 12-digit Aadhaar, optionally grouped as 4-4-4.
AADHAAR_RE = re.compile(r"\b\d{4}\s?\d{4}\s?\d{4}\b")

# Indian mobile numbers written with an optional +91 prefix.
PHONE_RE = re.compile(r"(?:\+91[\s-]*)?\b\d{5}[\s-]?\d{5}\b")


def redact_text(text: str) -> Tuple[str, List[str]]:
    """Return redacted text and the labels of what was removed."""
    labels: List[str] = []
    redacted = text

    if AADHAAR_RE.search(redacted):
        redacted = AADHAAR_RE.sub("[redacted Aadhaar]", redacted)
        labels.append("aadhaar")

    if PHONE_RE.search(redacted):
        redacted = PHONE_RE.sub("[redacted phone]", redacted)
        labels.append("phone")

    return redacted, labels
