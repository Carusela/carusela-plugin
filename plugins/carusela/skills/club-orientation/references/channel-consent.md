# SMS and WhatsApp consent

The club keeps each contact's SMS and WhatsApp decision per phone number, apart from the address's
email consent and from each other. The owner writes them: `record_contact_channel_consent` for one
decision the owner knows, `import_contact_channel_consents` for up to 500 entries from another
system's export. `get_contact_channel_consents` reads them back, by number or by address. None of
them sends a message, starts a campaign or creates a member, a lead or a list membership. Email
consent from the same export still goes through the newsletter routes in `newsletter-list.md`.

**Never infer one channel from another.** An SMS consent is not a WhatsApp consent, even when the
owner asks for it: send each channel the source states as its own entry, and leave out a channel
the source says nothing about. **Never fill in a date.** A consent needs the date the person agreed
and where, from the source. A join date, the import time or today is never a consent date. A source
that only says the number can receive messages is `unknown`, with that fact in `evidence`.

Map each row of the source's export to entries, one channel each:

| The source says | `status` | `decided_at` | `evidence` |
|---|---|---|---|
| An explicit SMS opt-in, with the date it was given | `consented`, with `consent_source` naming the form or list | that date | |
| An explicit SMS opt-in with no date | `unknown` | left out | the opt-in as the source states it |
| The person said no when asked | `declined` | the source's date, or left out | |
| The person agreed and later removed themselves from SMS | `withdrawn` | the removal date, or left out | |
| The number may not be messaged (a blocked file, a carrier or unwanted-number flag) | `blocked` | the source's date, or left out | the flag |
| Only that the number can receive messages, or that it is on a list | `unknown` | left out | the fact |

An undated refusal is taken as true when the export was taken, so it is still kept. `exported_at`
is when the owner downloaded the export, and `attestation` is the owner's own confirmation, asked
of them, never set for them: send `true` only after they confirm.

A Smoove export, as an example. Smoove's contact file has `canReceiveSmsMessages`; an account may
also have its own SMS opt-in column and its date (`sms_marketing_opt_in` and
`sms_marketing_opt_in_at`, or their Hebrew names), and separate files of blocked and unauthorized
contacts. Read `canReceiveSmsMessages: false` and the blocked file as `blocked`. Read
`canReceiveSmsMessages: true` alone, or a contact in the unauthorized file, as `unknown` with that
fact in `evidence`. Read the opt-in column as above. Smoove holds nothing about WhatsApp, so a
Smoove export sends no WhatsApp entry at all.

```json
{
  "import_source": "smoove-export-2026-10",
  "exported_at": "2026-10-25T09:00:00+03:00",
  "attestation": true,
  "entries": [
    { "channel": "sms", "phone": "050-1234567", "email": "dana@example.com", "status": "consented",
      "decided_at": "2025-03-01T10:00:00+02:00", "consent_source": "smoove:list-newsletter",
      "source_record_id": "18273" },
    { "channel": "sms", "phone": "052-7654321", "status": "unknown",
      "evidence": { "canReceiveSmsMessages": true, "sms_marketing_opt_in": true }, "source_record_id": "18274" },
    { "channel": "sms", "phone": "054-1112222", "status": "declined",
      "evidence": { "sms_marketing_opt_in": false }, "source_record_id": "18275" },
    { "channel": "sms", "phone": "053-3334444", "status": "blocked",
      "evidence": { "canReceiveSmsMessages": false }, "source_record_id": "18276" }
  ]
}
```

The second entry has an opt-in with no date, so it stays `unknown`; the third is a refusal with no
date. A Rav Messer export's phone removal flag (`unsubscribed_phone`) is a `withdrawn`, and its
unwanted-number flag (`unwanted_phone`) a `blocked`.

Send the phone as the file holds it. An Israeli number needs its 0 or +972; a number a spreadsheet
stripped of its leading 0 is refused as `phone_ambiguous`: ask the owner for the original file, never
add the 0 yourself. `evidence` holds at most 20 flat facts of at most 64 characters each, never an
address or a phone.

The answer gives each entry's `outcome` and the number's state on that channel by position, and
each refused entry's position and reason: tell the owner the counts and the reasons, never the
numbers. The same export again adds nothing (`already_imported`). A later export never brings back
someone who refused (`skipped_withdrawn`), and a decision the owner recorded in the club wins over
the source unless the source holds a later refusal (`skipped_club_decision`).

Both write tools are refused while no version of the data processing agreement names SMS and
WhatsApp consent ("does not name SMS and WhatsApp consent yet"): tell the owner it is not open yet,
and do not retry. Once a version names it, a refusal naming the agreement means the club's owner has
not accepted that version; they accept it on the admin's legal screen. After a member's data was
deleted, a consent or an unknown from before the deletion is not kept for their address or their
numbers (`skipped_deleted`, `refused_address_deleted`, `refused_number_deleted`), and a refusal
paired with their deleted address comes in without it (`appended_without_address`,
`recorded_without_address`). Never retry those without the address to get them in.
