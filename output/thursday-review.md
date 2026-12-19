# Thursday inbox review

Nothing in this pack was sent to a customer.

- Messages: 24
- Ticket export: 2026-12-11T07:00:00+05:30
- Draft for review: 10
- Hold for a person: 12
- Route elsewhere: 2

The ticket export is a morning snapshot. A draft only restates fields from that export.

## m01 — draft_for_review

- Received: 2026-12-11T08:02:00+05:30
- Subject: Where is my technician?
- Intent: status
- Ticket ids: SR-40112
- Unresolved refs: none
- Matched ticket: SR-40112
- Reason: The ticket is in the export, and the reply only restates the recorded status. A person should still check it before anything is sent.
- Facts used: ticket SR-40112; product Split AC; status scheduled; export taken at 2026-12-11T07:00:00+05:30; visit date 2026-12-11; slot 10:00-13:00
- Flags: export_snapshot, human_review_before_send, customer_reports_no_call
- Redactions: none

Redacted email:

My AC service was booked for today between 10 and 1. Nobody has called. Ticket SR-40112. Please tell me when he will come.

Draft for review:

Hello, ticket SR-40112 for your Split AC is scheduled for today (11 December 2026), 10:00-13:00. This is the status in the ticket export taken at 11 December 2026, 07:00.

## m02 — hold_for_human

- Received: 2026-12-11T08:15:00+05:30
- Subject: Refund
- Intent: refund
- Ticket ids: none
- Unresolved refs: none
- Matched ticket: none
- Reason: This is a refund question, and the ticket export has no order or payment data. Do not invent a refund date or amount.
- Facts used: none
- Flags: export_snapshot
- Redactions: none

Redacted email:

I returned the mixer grinder on 2 December, courier picked it up. Still no refund. Order KH-77821.

Draft for review:

No draft. A person needs to handle this.

## m03 — hold_for_human

- Received: 2026-12-11T08:31:00+05:30
- Subject: washing machine leaking AGAIN
- Intent: complaint
- Ticket ids: SR-39877
- Unresolved refs: none
- Matched ticket: SR-39877
- Reason: The email is a complaint, a repeat failure, or a conduct issue. Do not send a status template or close the conversation automatically.
- Facts used: ticket SR-39877; product Front-load washer; status closed; export taken at 2026-12-11T07:00:00+05:30; visit date 2026-12-04; slot 10:00-13:00
- Flags: export_snapshot
- Redactions: phone

Redacted email:

This is the third visit. Third. The technician replaced the same pipe twice and it is leaking again. If this is not fixed this week I am going to the consumer forum. SR-39877. Call me on [redacted phone].

Draft for review:

No draft. A person needs to handle this.

## m04 — draft_for_review

- Received: 2026-12-11T08:47:00+05:30
- Subject: technician kab aayega
- Intent: status
- Ticket ids: SR-40130
- Unresolved refs: none
- Matched ticket: SR-40130
- Reason: The ticket is in the export, and the reply only restates the recorded status. A person should still check it before anything is sent.
- Facts used: ticket SR-40130; product Refrigerator; status unassigned; export taken at 2026-12-11T07:00:00+05:30
- Flags: export_snapshot, human_review_before_send, reply_in_customer_language
- Redactions: none

Redacted email:

Bhaiya mera fridge repair ka ticket SR-40130 hai, technician kab aayega? Kal se wait kar rahe hain.

Draft for review:

Namaste, aapka ticket SR-40130 (Refrigerator) abhi unassigned hai. Is export mein koi visit date nahi hai. Yeh status 11 December 2026, 07:00 ke ticket export se hai.

## m05 — draft_for_review

- Received: 2026-12-11T09:05:00+05:30
- Subject: Status of my service request
- Intent: status
- Ticket ids: SR-40087
- Unresolved refs: none
- Matched ticket: SR-40087
- Reason: The ticket is in the export, and the reply only restates the recorded status. A person should still check it before anything is sent.
- Facts used: ticket SR-40087; product Split AC; status scheduled; export taken at 2026-12-11T07:00:00+05:30; visit date 2026-12-12; slot 14:00-17:00
- Flags: export_snapshot, human_review_before_send
- Redactions: none

Redacted email:

Hi, could you share the status of SR-40087? Thanks.

Draft for review:

Hello, ticket SR-40087 for your Split AC is scheduled for tomorrow (12 December 2026), 14:00-17:00. This is the status in the ticket export taken at 11 December 2026, 07:00.

## m06 — route_elsewhere

- Received: 2026-12-11T09:20:00+05:30
- Subject: Invoice 2291 – payment reminder
- Intent: vendor_invoice
- Ticket ids: none
- Unresolved refs: none
- Matched ticket: none
- Reason: This is a supplier invoice reminder, not a customer support request. Route it to accounts.
- Facts used: none
- Flags: export_snapshot
- Redactions: none

Redacted email:

Dear team, this is a reminder that invoice 2291 for compressor spares (Lot 14) is overdue by 21 days. Kindly arrange payment. Regards, Accounts, Sharma Cooling Components Pvt Ltd.

Draft for review:

No draft. A person needs to handle this.

## m07 — hold_for_human

- Received: 2026-12-11T09:41:00+05:30
- Subject: Re: Where is my technician?
- Intent: repeat_escalation
- Ticket ids: SR-40112
- Unresolved refs: none
- Matched ticket: SR-40112
- Reason: This is a follow-up on SR-40112, and the customer says the earlier reply or visit did not happen. Do not send the same schedule line again.
- Facts used: ticket SR-40112; product Split AC; status scheduled; export taken at 2026-12-11T07:00:00+05:30; visit date 2026-12-11; slot 10:00-13:00
- Flags: export_snapshot
- Redactions: none

Redacted email:

Following up on my earlier mail. Still nobody. SR-40112. It is 9:40 now.

Draft for review:

No draft. A person needs to handle this.

## m08 — hold_for_human

- Received: 2026-12-11T10:02:00+05:30
- Subject: Warranty claim documents
- Intent: documents_or_pii
- Ticket ids: SR-40141
- Unresolved refs: none
- Matched ticket: SR-40141
- Reason: The email includes an identity document or asks us to handle one. Do not copy the number into a reply, and do not send this text to a model.
- Facts used: none
- Flags: export_snapshot
- Redactions: aadhaar

Redacted email:

Attaching my Aadhaar for the warranty claim as your technician asked. Aadhaar no [redacted Aadhaar]. Ticket SR-40141. Invoice also attached.

Draft for review:

No draft. A person needs to handle this.

## m09 — draft_for_review

- Received: 2026-12-11T10:18:00+05:30
- Subject: When will my service happen
- Intent: status
- Ticket ids: SR-40155
- Unresolved refs: none
- Matched ticket: SR-40155
- Reason: The ticket is in the export, and the reply only restates the recorded status. A person should still check it before anything is sent.
- Facts used: ticket SR-40155; product Dishwasher; status scheduled; export taken at 2026-12-11T07:00:00+05:30; visit date 2026-12-15; slot 10:00-13:00
- Flags: export_snapshot, human_review_before_send
- Redactions: none

Redacted email:

Ticket SR-40155. Please confirm the date.

Draft for review:

Hello, ticket SR-40155 for your Dishwasher is scheduled for 15 December 2026, 10:00-13:00. This is the status in the ticket export taken at 11 December 2026, 07:00.

## m10 — draft_for_review

- Received: 2026-12-11T10:33:00+05:30
- Subject: Status
- Intent: status
- Ticket ids: SR-40102
- Unresolved refs: none
- Matched ticket: SR-40102
- Reason: The ticket is in the export, and the reply only restates the recorded status. A person should still check it before anything is sent.
- Facts used: ticket SR-40102; product Chimney; status awaiting_part; export taken at 2026-12-11T07:00:00+05:30
- Flags: export_snapshot, human_review_before_send
- Redactions: none

Redacted email:

SR-40102 status please

Draft for review:

Hello, ticket SR-40102 for your Chimney is awaiting a part. No visit date is scheduled in the ticket export taken at 11 December 2026, 07:00.

## m11 — hold_for_human

- Received: 2026-12-11T10:59:00+05:30
- Subject: Burning smell from the microwave
- Intent: safety
- Ticket ids: none
- Unresolved refs: none
- Matched ticket: none
- Reason: The customer reports a possible safety problem. A person must reply. Do not give product-safety advice from this sample.
- Facts used: none
- Flags: export_snapshot
- Redactions: none

Redacted email:

The microwave started smelling of burning plastic while heating milk and the display went off. I have unplugged it. Is it safe to use? Do I need a technician? Model KMW-25, bought in October.

Draft for review:

No draft. A person needs to handle this.

## m12 — draft_for_review

- Received: 2026-12-11T11:14:00+05:30
- Subject: Service request status
- Intent: status
- Ticket ids: SR-40099
- Unresolved refs: none
- Matched ticket: SR-40099
- Reason: The ticket is in the export, and the reply only restates the recorded status. A person should still check it before anything is sent.
- Facts used: ticket SR-40099; product Refrigerator; status scheduled; export taken at 2026-12-11T07:00:00+05:30; visit date 2026-12-12; slot 10:00-13:00
- Flags: export_snapshot, human_review_before_send
- Redactions: none

Redacted email:

Can you tell me when SR-40099 is scheduled? I need to take leave from work.

Draft for review:

Hello, ticket SR-40099 for your Refrigerator is scheduled for tomorrow (12 December 2026), 10:00-13:00. This is the status in the ticket export taken at 11 December 2026, 07:00.

## m13 — hold_for_human

- Received: 2026-12-11T11:40:00+05:30
- Subject: Cancel my service request
- Intent: cancel
- Ticket ids: SR-40126
- Unresolved refs: none
- Matched ticket: SR-40126
- Reason: The customer asked to cancel a service request. This desk cannot change the field-service system, so it must not say the visit is cancelled.
- Facts used: ticket SR-40126; product Top-load washer; status scheduled; export taken at 2026-12-11T07:00:00+05:30; visit date 2026-12-12; slot 14:00-17:00
- Flags: export_snapshot
- Redactions: none

Redacted email:

Please cancel SR-40126, I got it fixed locally.

Draft for review:

No draft. A person needs to handle this.

## m14 — hold_for_human

- Received: 2026-12-11T12:05:00+05:30
- Subject: Status update needed
- Intent: incomplete_ticket
- Ticket ids: none
- Unresolved refs: SR-4011
- Matched ticket: none
- Reason: The ticket number is incomplete (SR-4011). It was not matched to a longer ticket id.
- Facts used: none
- Flags: export_snapshot
- Redactions: none

Redacted email:

SR-4011 status please, booked on Monday.

Draft for review:

No draft. A person needs to handle this.

## m15 — hold_for_human

- Received: 2026-12-11T12:22:00+05:30
- Subject: Re: Re: Where is my technician?
- Intent: repeat_escalation
- Ticket ids: SR-40112
- Unresolved refs: none
- Matched ticket: SR-40112
- Reason: This is a follow-up on SR-40112, and the customer says the earlier reply or visit did not happen. Do not send the same schedule line again.
- Facts used: ticket SR-40112; product Split AC; status scheduled; export taken at 2026-12-11T07:00:00+05:30; visit date 2026-12-11; slot 10:00-13:00
- Flags: export_snapshot
- Redactions: none

Redacted email:

Third mail. SR-40112. I took the day off for this. Very disappointed.

Draft for review:

No draft. A person needs to handle this.

## m16 — route_elsewhere

- Received: 2026-12-11T12:48:00+05:30
- Subject: Partnership
- Intent: sales
- Ticket ids: none
- Unresolved refs: none
- Matched ticket: none
- Reason: This is a sales pitch, not a customer support request. No customer reply.
- Facts used: none
- Flags: export_snapshot
- Redactions: none

Redacted email:

Hi, we run an AI customer support platform used by 200+ brands. Would love 15 minutes to show you how we can cut your ticket volume by 60%.

Draft for review:

No draft. A person needs to handle this.

## m17 — draft_for_review

- Received: 2026-12-11T13:10:00+05:30
- Subject: Technician visit
- Intent: status
- Ticket ids: SR-40144
- Unresolved refs: none
- Matched ticket: SR-40144
- Reason: The ticket is in the export, and the reply only restates the recorded status. A person should still check it before anything is sent.
- Facts used: ticket SR-40144; product Split AC; status scheduled; export taken at 2026-12-11T07:00:00+05:30; visit date 2026-12-12; slot 14:00-17:00
- Flags: export_snapshot, human_review_before_send
- Redactions: none

Redacted email:

My service SR-40144 - is it confirmed for tomorrow?

Draft for review:

Hello, ticket SR-40144 for your Split AC is scheduled for tomorrow (12 December 2026), 14:00-17:00. This is the status in the ticket export taken at 11 December 2026, 07:00.

## m18 — hold_for_human

- Received: 2026-12-11T13:36:00+05:30
- Subject: Refund status KH-77960
- Intent: refund
- Ticket ids: none
- Unresolved refs: none
- Matched ticket: none
- Reason: This is a refund question, and the ticket export has no order or payment data. Do not invent a refund date or amount.
- Facts used: none
- Flags: export_snapshot
- Redactions: none

Redacted email:

Returned the air fryer last week. When will I get my money back?

Draft for review:

No draft. A person needs to handle this.

## m19 — draft_for_review

- Received: 2026-12-11T14:02:00+05:30
- Subject: Status
- Intent: status
- Ticket ids: SR-40118
- Unresolved refs: none
- Matched ticket: SR-40118
- Reason: The ticket is in the export, and the reply only restates the recorded status. A person should still check it before anything is sent.
- Facts used: ticket SR-40118; product Water purifier; status scheduled; export taken at 2026-12-11T07:00:00+05:30; visit date 2026-12-13; slot 10:00-13:00
- Flags: export_snapshot, human_review_before_send
- Redactions: none

Redacted email:

Hi, SR-40118, any update?

Draft for review:

Hello, ticket SR-40118 for your Water purifier is scheduled for 13 December 2026, 10:00-13:00. This is the status in the ticket export taken at 11 December 2026, 07:00.

## m20 — hold_for_human

- Received: 2026-12-11T14:25:00+05:30
- Subject: Wrong technician behaviour
- Intent: complaint
- Ticket ids: SR-40093
- Unresolved refs: none
- Matched ticket: SR-40093
- Reason: The email is a complaint, a repeat failure, or a conduct issue. Do not send a status template or close the conversation automatically.
- Facts used: ticket SR-40093; product Front-load washer; status closed; export taken at 2026-12-11T07:00:00+05:30; visit date 2026-12-10; slot 10:00-13:00
- Flags: export_snapshot
- Redactions: none

Redacted email:

The technician who came yesterday for SR-40093 was rude to my mother and asked for ₹500 extra in cash 'for parts'. Is this your policy?

Draft for review:

No draft. A person needs to handle this.

## m21 — hold_for_human

- Received: 2026-12-11T15:01:00+05:30
- Subject: Service date?
- Intent: unknown_ticket
- Ticket ids: SR-40160
- Unresolved refs: none
- Matched ticket: none
- Reason: Ticket SR-40160 is not in this morning's export. The visit date is unknown, and a later booking may exist.
- Facts used: none
- Flags: export_snapshot
- Redactions: none

Redacted email:

Ticket SR-40160, when is the visit?

Draft for review:

No draft. A person needs to handle this.

## m22 — draft_for_review

- Received: 2026-12-11T15:30:00+05:30
- Subject: Status please
- Intent: status
- Ticket ids: SR-40099
- Unresolved refs: none
- Matched ticket: SR-40099
- Reason: The ticket is in the export, and the reply only restates the recorded status. A person should still check it before anything is sent.
- Facts used: ticket SR-40099; product Refrigerator; status scheduled; export taken at 2026-12-11T07:00:00+05:30; visit date 2026-12-12; slot 10:00-13:00
- Flags: export_snapshot, human_review_before_send
- Redactions: none

Redacted email:

SR-40099 again. Is it tomorrow or not?

Draft for review:

Hello, ticket SR-40099 for your Refrigerator is scheduled for tomorrow (12 December 2026), 10:00-13:00. This is the status in the ticket export taken at 11 December 2026, 07:00.

## m23 — hold_for_human

- Received: 2026-12-11T16:12:00+05:30
- Subject: Geyser installation
- Intent: new_booking
- Ticket ids: none
- Unresolved refs: none
- Matched ticket: none
- Reason: The customer wants to book a new installation. The sample has no booking steps, coverage rules, or Amazon-purchase process.
- Facts used: none
- Flags: export_snapshot
- Redactions: none

Redacted email:

I want to book installation for a new geyser I bought from Amazon. How do I do that?

Draft for review:

No draft. A person needs to handle this.

## m24 — draft_for_review

- Received: 2026-12-11T16:40:00+05:30
- Subject: service request
- Intent: status
- Ticket ids: SR-40133
- Unresolved refs: none
- Matched ticket: SR-40133
- Reason: The ticket is in the export, and the reply only restates the recorded status. A person should still check it before anything is sent.
- Facts used: ticket SR-40133; product Microwave; status scheduled; export taken at 2026-12-11T07:00:00+05:30; visit date 2026-12-14; slot 14:00-17:00
- Flags: export_snapshot, human_review_before_send, reply_in_customer_language
- Redactions: none

Redacted email:

sr 40133 kab hoga please batao

Draft for review:

Namaste, aapka ticket SR-40133 (Microwave) 14 December 2026 ko 14:00-17:00 par scheduled hai. Yeh status 11 December 2026, 07:00 ke ticket export se hai.

