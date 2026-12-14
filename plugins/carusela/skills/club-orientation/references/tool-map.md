# The tool map, by job

## The tool map, by job

| The user wants to | Tools |
|---|---|
| See what exists | `get_club_overview`, `list_content`, `get_config`, `get_member_stats` |
| Add or edit a course | `manage_course` (lessons come with it, in the same call) |
| Add a recording, tutorial, guide or AI agent | `manage_library_item` |
| Add an event or a group | `manage_event`, `manage_group` |
| Organise | `manage_category`, `set_content_visibility` |
| Change words | `update_club_copy` |
| Change colours, logos or the home page's block order | `preview_design_change`, which publishes in the same call |
| Bring in a video or upload a file | `attach_media` |
| Bring in members from another system | `import_members` |
| Send members their access invite, after an import | `send_member_access_invites`: the first call sends nothing and returns the count and the skipped members; tell the owner the number, and send only after their yes |
| Write and send a mailing or a series | Write and lay it out with [write-emails](../../write-emails/SKILL.md); then `manage_email_campaign`, `manage_email_series`. Leave `sender_address` out: the mail goes from the club's default address, which `get_mailing_sender` names (`primary_address`, the club's verified domain, while `addresses.club_default` is null). Name an address only when the owner asks for a different one, and only one from `addresses.list`. Sending needs the owner's yes to the recipient count |
| Bring in a newsletter list | A file, or over about 500 rows: `get_mailing_upload`. A short list: `import_mailing_contacts`, or `stage_mailing_contacts` when the club already sends (see `newsletter-list.md`) |
| See or change the club's mailing lists and tags, and who is on them | `list_mailing_lists` (counts per state, no address), `get_mailing_list_members`, `get_person_mailing_lists` (every list and tag one address is on), `manage_mailing_list` (create, rename, archive or unarchive; there is no delete), `manage_mailing_list_members` (add as active, or set active or left; `stopped` belongs to the club's automations). An owner or admin seat only. A list is not consent: who may be mailed is the club's consents and do-not-mail list. Adding someone or setting them active can start a series for them: the tool then refuses and gives the number of people, so tell the owner that number and repeat the call with `confirm_recipient_count` only after their yes |
| Keep contacts' SMS and WhatsApp consent, or read it | `record_contact_channel_consent` for one decision, `import_contact_channel_consents` for a source's export, `get_contact_channel_consents` to read (see `channel-consent.md`). Nothing sends SMS or WhatsApp |
| Fix an address someone typed wrong (a list or tag contact, a webinar registrant, a lead), or a lead's name or phone | `correct_contact_address` with the address as stored and the right one. It moves the person with their lead, lists and tags, registrations and series place, and keeps an unsubscribe. Never offer to add the right address as a new contact instead: a new address has none of their consent or registration, so the club's mail does not reach it, and the wrong one stays on the list. When it refuses (a member's sign-in address, an address already in the club, an unsubscribed address, a linked SMS or WhatsApp consent), tell the owner its reason. A member's sign-in address changes with `manage_member` `change_email` |
| Plan or resume a move from Rav Messer | [migrate-from-rav-messer](../../migrate-from-rav-messer/SKILL.md), including the supported series import route and optional Schooler access |
| See the mail imported from another mailing system | `get_imported_mail`, and `preview_email` with `imported_message_id` for one email. They are stored in the club as drafts and an archive; reading them emails nobody |
| Copy the images of imported mail into the club | `copy_imported_mail_images`, called until `done` is true; `get_imported_mail` lists each email's `image_finding_codes`, and with its `message_id` its `image_findings` |
| See what is for sale, and whether the club can sell | `get_commerce_catalog`, `get_commerce_changes`, `get_commerce_readiness` |
| Set a price, an offer, a trial, a coupon or a member tier | `manage_offer`, `manage_coupon`, `manage_membership_tier`, then `apply_commerce_changes` |
| Choose which price a course page shows, or see where each offer sells | `get_course_offers`, then `manage_offer` with `isCoursePrimary: true` and `apply_commerce_changes` |
| Build a Sales page and its Funnel | see `build-sales-funnel` |
| Refund a member's purchase or subscription charge | `list_club_purchases`, then `refund_member_purchase` |
| See what has been done | `get_audit_log` |
| Ask how Carusela works, where a setting is, or whether something is supported or coming | `search_carusela_help` first, before answering from memory; it needs no club, and a question with no answer may be noted on the owner's support timeline (see `onboard-to-carusela`) |
| Ask the Carusela team for something no tool and no admin screen does, or report something broken | `submit_support_request` (see `references/asking-the-team.md`) |
