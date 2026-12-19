"""One command: review the sample inbox and write the pack."""

from __future__ import annotations

from inbox_review.pipeline import DEFAULT_OUTPUT, run


def main() -> None:
    result = run()
    counts = result["counts"]
    print("Reviewed {0} messages. Nothing was sent.".format(result["message_count"]))
    print("draft_for_review: {0}".format(counts.get("draft_for_review", 0)))
    print("hold_for_human: {0}".format(counts.get("hold_for_human", 0)))
    print("route_elsewhere: {0}".format(counts.get("route_elsewhere", 0)))
    print("Wrote {0}".format(DEFAULT_OUTPUT / "thursday-review.md"))
    print("Wrote {0}".format(DEFAULT_OUTPUT / "thursday-review.json"))


if __name__ == "__main__":
    main()
