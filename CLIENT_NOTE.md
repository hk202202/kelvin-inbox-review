# Note for Kelvin Customer Operations

I reviewed last Thursday’s 24 support emails against the ticket export taken at 07:00 that morning. The first thing I would put in front of your team is a review pack, not an automatic reply.

The pack covers all 24 messages. Ten have a draft that only restates a ticket already in the export: the product, the status, and the visit date or slot when those fields exist. Twelve are held for a person. Two are not customer support: a supplier invoice reminder and a sales pitch.

I would not switch on automatic replies by Monday, and I would not send this inbox to a model as it arrived. One message includes an Aadhaar number. Another includes a phone number and a threat to go to the consumer forum. A microwave email reports a burning smell. A cancellation request is still open in the export. Two refund emails have no order or payment record in the files you sent. Ticket `SR-4011` is incomplete, and `SR-40160` is not in the morning export. A same-day AC ticket was followed by two more emails saying nobody had come. A status template would ignore that.

The export also cannot support every status answer. It is a morning snapshot. It does not show live dispatch, refunds, or whether a visit was cancelled after 07:00. Two tickets in the “open” export are already closed.

What I would do next is have the team review this pack, then connect a live ticket lookup. After that, a narrow pilot could send plain status replies only when the live ticket matches and the email asks only for that status. Everything else should stay with a person.

At about 1,800 emails a week, this rules-based review is cheap to run: it needs no model call. If you later use a model only to smooth the wording of already-approved status drafts, after redaction, a small model at roughly a thousand tokens per email would be on the order of a few dollars a week. The cost that matters is review time, not the model bill.

Your team can trust this only if a person can open each decision, see the ticket fields used, edit a draft, and reject a hold. A correction should change the rule or the source data. It should not silently send the next similar email.
