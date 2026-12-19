# Kelvin inbox review desk

This reviews one day of Kelvin Home Appliances support email against the morning ticket export. It writes a review pack. It does not send mail, and it does not call a model.

## Live desk

The same review pack can be opened in a browser. The page runs the review rules and shows each message. It does not send mail.

```bash
python3 -c "from wsgiref.simple_server import make_server; from app import app; make_server('127.0.0.1', 8765, app).serve_forever()"
```

Then open `http://127.0.0.1:8765`.

## Run

Python 3.9 or later. No packages to install.

```bash
python3 -m inbox_review
```

That command reads `data/client-inbox.json` and writes:

- `output/thursday-review.md` — the pack a support lead can read
- `output/thursday-review.json` — the same decisions in a form a later tool can use

## Samples

The client sample is in the repo. It is invented data.

- `samples/client-inbox.json` — the original download: brief, inbox, and ticket export
- `samples/client-brief.json` — the Head of Customer Operations request
- `samples/inbox.json` — last Thursday's 24 emails
- `samples/open-tickets.json` — the 07:00 ticket export
- `samples/thursday-decisions.md` — the sample decision for all 24 messages
- `data/client-inbox.json` — the same sample the run command reads
- `output/thursday-review.md` and `output/thursday-review.json` — the full sample review pack

## Test

```bash
python3 -m unittest
```

The tests cover exact ticket matching, Aadhaar and phone redaction, and the messages that must not receive a drafted reply.

## What the pack does

- Matches a full ticket id only, including `SR-40133`, `SR 40133`, and `sr 40133`.
- Leaves a short id such as `SR-4011` unmatched.
- Drafts a reply only when the ticket is in the export and the draft can restate that record.
- Holds refunds, cancellations, safety questions, complaints, missing tickets, identity documents, and repeat no-show follow-ups.
- Routes the supplier invoice and the sales pitch away from customer support.
- Redacts Aadhaar and phone numbers before they are written into the pack.

Every draft is marked for a person to review. Nothing is marked as sent.

## One thing to change

The ticket file is a 07:00 snapshot. The next useful change is a live ticket lookup, so a draft cannot restate a visit that has already slipped.
