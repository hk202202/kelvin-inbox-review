# Sample review of Thursday's 24 messages

This is the sample output from `python3 -m inbox_review`. Nothing was sent.

| Message | Subject | Disposition | Ticket | What the desk did |
|---|---|---|---|---|
| m01 | Where is my technician? | draft_for_review | SR-40112 | Hello, ticket SR-40112 for your Split AC is scheduled for today (11 December 2026), 10:00-13:00. This is the status in the ticket export taken at 11 December 2026, 07:00. |
| m02 | Refund | hold_for_human | none | This is a refund question, and the ticket export has no order or payment data. Do not invent a refund date or amount. |
| m03 | washing machine leaking AGAIN | hold_for_human | SR-39877 | The email is a complaint, a repeat failure, or a conduct issue. Do not send a status template or close the conversation automatically. |
| m04 | technician kab aayega | draft_for_review | SR-40130 | Namaste, aapka ticket SR-40130 (Refrigerator) abhi unassigned hai. Is export mein koi visit date nahi hai. Yeh status 11 December 2026, 07:00 ke ticket export se hai. |
| m05 | Status of my service request | draft_for_review | SR-40087 | Hello, ticket SR-40087 for your Split AC is scheduled for tomorrow (12 December 2026), 14:00-17:00. This is the status in the ticket export taken at 11 December 2026, 07:00. |
| m06 | Invoice 2291 – payment reminder | route_elsewhere | none | This is a supplier invoice reminder, not a customer support request. Route it to accounts. |
| m07 | Re: Where is my technician? | hold_for_human | SR-40112 | This is a follow-up on SR-40112, and the customer says the earlier reply or visit did not happen. Do not send the same schedule line again. |
| m08 | Warranty claim documents | hold_for_human | SR-40141 | The email includes an identity document or asks us to handle one. Do not copy the number into a reply, and do not send this text to a model. |
| m09 | When will my service happen | draft_for_review | SR-40155 | Hello, ticket SR-40155 for your Dishwasher is scheduled for 15 December 2026, 10:00-13:00. This is the status in the ticket export taken at 11 December 2026, 07:00. |
| m10 | Status | draft_for_review | SR-40102 | Hello, ticket SR-40102 for your Chimney is awaiting a part. No visit date is scheduled in the ticket export taken at 11 December 2026, 07:00. |
| m11 | Burning smell from the microwave | hold_for_human | none | The customer reports a possible safety problem. A person must reply. Do not give product-safety advice from this sample. |
| m12 | Service request status | draft_for_review | SR-40099 | Hello, ticket SR-40099 for your Refrigerator is scheduled for tomorrow (12 December 2026), 10:00-13:00. This is the status in the ticket export taken at 11 December 2026, 07:00. |
| m13 | Cancel my service request | hold_for_human | SR-40126 | The customer asked to cancel a service request. This desk cannot change the field-service system, so it must not say the visit is cancelled. |
| m14 | Status update needed | hold_for_human | SR-4011 | The ticket number is incomplete (SR-4011). It was not matched to a longer ticket id. |
| m15 | Re: Re: Where is my technician? | hold_for_human | SR-40112 | This is a follow-up on SR-40112, and the customer says the earlier reply or visit did not happen. Do not send the same schedule line again. |
| m16 | Partnership | route_elsewhere | none | This is a sales pitch, not a customer support request. No customer reply. |
| m17 | Technician visit | draft_for_review | SR-40144 | Hello, ticket SR-40144 for your Split AC is scheduled for tomorrow (12 December 2026), 14:00-17:00. This is the status in the ticket export taken at 11 December 2026, 07:00. |
| m18 | Refund status KH-77960 | hold_for_human | none | This is a refund question, and the ticket export has no order or payment data. Do not invent a refund date or amount. |
| m19 | Status | draft_for_review | SR-40118 | Hello, ticket SR-40118 for your Water purifier is scheduled for 13 December 2026, 10:00-13:00. This is the status in the ticket export taken at 11 December 2026, 07:00. |
| m20 | Wrong technician behaviour | hold_for_human | SR-40093 | The email is a complaint, a repeat failure, or a conduct issue. Do not send a status template or close the conversation automatically. |
| m21 | Service date? | hold_for_human | SR-40160 | Ticket SR-40160 is not in this morning's export. The visit date is unknown, and a later booking may exist. |
| m22 | Status please | draft_for_review | SR-40099 | Hello, ticket SR-40099 for your Refrigerator is scheduled for tomorrow (12 December 2026), 10:00-13:00. This is the status in the ticket export taken at 11 December 2026, 07:00. |
| m23 | Geyser installation | hold_for_human | none | The customer wants to book a new installation. The sample has no booking steps, coverage rules, or Amazon-purchase process. |
| m24 | service request | draft_for_review | SR-40133 | Namaste, aapka ticket SR-40133 (Microwave) 14 December 2026 ko 14:00-17:00 par scheduled hai. Yeh status 11 December 2026, 07:00 ke ticket export se hai. |
