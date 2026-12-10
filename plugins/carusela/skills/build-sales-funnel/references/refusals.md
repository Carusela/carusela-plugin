# Refusals and what they mean

| The tool says | It means | Do |
|---|---|---|
| needs the `commerce` (or `design_publish`) capability, or the seat does not hold it | wrong role, or wrong club | `list_my_clubs`; otherwise a person with that seat does it |
| the club is suspended and accepts no changes | the owner has to restore the club from the platform billing page | stop and tell the owner; retrying does not help |
| an existing draft requires its exact revision | `draft_id` sent without `expected_revision`, or the reverse | send both |
| `confirmation_token` is no longer accepted by any tool | an old instruction sent the retired argument | call again with the same arguments without it, after reading the current state |
| a selected draft is no longer staged at that revision | it was already applied, abandoned or revised, most often by the same apply arriving twice | `get_commerce_changes` and `get_audit_log`; do not stage the same change again on this alone |
| a live row changed after this draft was staged | the offer, tier or coupon was edited outside the draft | `get_commerce_catalog`, then revise the draft with its `manage_` tool (`draft_id`, `expected_revision`) or abandon it |
| the draft or the publication history moved | somebody saved since your read | `get_sales_page` or `get_sales_funnel`; call again only when what is saved is still what the owner asked for |
| nothing changed, because this Funnel needs repairs first | `get_sales_funnel` has a non-empty `repairs`, each listed in the refusal as `path/code: message` (a step or bump card adds its index, `steps[0]`); a retry meets the same refusal until they are made | tell the owner what each repair says; a `selected_offer_unavailable` card is cleared by saving a draft with another offer (`list_funnel_followup_offers`, then `edit_sales_funnel_draft`); call again once `get_sales_funnel` shows no `repairs` |
| this no longer matches this club's Funnel | the draft, an offer or an A/B test moved during the call, and nothing changed | `get_sales_funnel` (`get_sales_funnel_experiments` for a test); call again only when what is saved is still what the owner asked for |
| `already_live` from `publish_sales_page` | the saved draft is already the live version | nothing to do; edit the draft first to change the page |
| this test is already running, or already ended | the same start or end arrived twice | `get_sales_funnel_experiments` for its status |
| a version was published, or another test is already running | the Funnel moved, or a second test was started while one runs | `get_sales_funnel_experiments`; end the running test first, calling again does not help while it runs |
| `request_id` already belongs to a different draft | the id was reused for a different request | reuse the original request unchanged, or pick a new id |
| slug already belongs to another Sales page | the slug is taken | choose another |
| language was sent, but language experiences are not enabled | `language` was passed on a club without language experiences | call again with the same arguments and no `language` |
| `free_primary_offer_not_supported` | the primary offer costs 0 | pick or stage a paid offer; free sign-ups belong in a lead funnel |
| `followup_offer_unavailable` on `steps` | that offer cannot be a step | pick from `list_funnel_followup_offers` |
| `order_bump_primary_incompatible` | the primary offer is neither a one-time course offer nor a member tier offer billed monthly or yearly | remove the bumps or change the primary offer |
| `order_bump_instalments_incompatible` | the bump allows fewer instalments than the primary offer | stage the bump offer with enough instalments, or pick another |
| `order_bump_offer_unavailable` | the bump offer fails the bump rules: it is not a one-time course offer that costs more than 0, or it is the primary offer or a step's offer | pick from `list_funnel_followup_offers` with `role: "order_bump"` |
| `duplicate_step_offer`, `step_self_target`, `step_target_unknown`, `step_target_cycle` | the step list cannot be walked | fix the ids and targets |
| `max_steps_exceeded`, `max_bumps_exceeded` | more than 12 steps, or more than 3 bumps (more than 1 on a monthly or yearly tier primary) | trim |
| `page_not_found` | a `pageSha256` this club never uploaded | `save_sales_funnel_page` first, then use the hash it returns |
| `funnel_products_unpublished` | an offer or product in the Funnel is unpublished | apply the commerce changes first, or publish through the commerce batch |
| nothing staged to publish, and the live version | a publish already consumed the draft, or none was ever saved | `get_sales_funnel` and `get_audit_log`; edit the draft only when the owner wants a change |
| "עדיין לא ניתן לשמור או לפרסם עיצוב ותוכן חדשים לעמוד התשלום." | the new checkout is turned off for this club right now | tell the owner. On a save: remove only what you added (`checkoutPresentation`, bump `card`/`bullets`) and save once more; if the read already had them, save nothing, even though the tool says to leave them out: leaving them out clears them. On a publish, rollback or A/B step: change nothing and do not retry |
| "את האחריות, הספירה לאחור ושורת השווי מפעילים ... רק במסך הניהול" with a link | the guarantee, countdown or value line is the owner's alone | give the owner the link. On a save: save once more with those fields exactly as read. On a publish, rollback or A/B step: do not retry; the owner does it from that link |
| "עדיין לא ניתן להפעיל ספירה לאחור או שורת שווי בעמוד התשלום." or "עדיין לא ניתן להפעיל אישור תנאים בעמוד התשלום." | these switches cannot be on yet, for anyone | keep them as read (off) and save once more; tell the owner |
| "עדיין לא ניתן להתחיל ניסוי שמשווה עיצובים או תוכן של עמוד התשלום." | the test's versions differ in the checkout | tell the owner; do not retry |
| "התוספת שנבחרה כאפשרות השנייה כבר אינה ברשימת התוספות..." | `pair_bump_offer_id` names a bump that is no longer in `orderBumps` | remove `pair_bump_offer_id` (or set it to a listed bump when the owner asks) and save once more |
| "הטיוטה כוללת תוכן לעמוד התשלום. קראו אותה שוב עם get_sales_funnel ושלחו את המסמך המלא עם checkoutPresentationFormat:1." | the document left out the marker or the checkout content the draft holds | `get_sales_funnel`, then send the whole document with `checkoutPresentationFormat: 1` and the content as read |
| `legacy_document_not_representable` | the old two-offer document shape was sent for a Funnel with bumps or more than two steps | send the whole document of section 5 (`funnel.md`) |
| `support_email_missing` or `commerce_support_email_required` | no confirmed support/cancellation email | ask the owner for the address; set `links.supportEmail` or use `/admin?tab=contact`, then recheck readiness |
| a Sales page readiness code, such as `primary_offer_unpublished` or `landing_page_empty` | the page is not ready to publish | fix what it names; `get_sales_page` lists them all |
| `attach_media`: upload_target is disabled | the old one-step upload, which stored a file with its metadata, is closed | `stage_upload`, the PUT, then `finalize_upload`, SVG included |
| the PUT to a staged `upload_url` answers HTTP 400 with `"statusCode": "415"` (`invalid_mime_type`) in the body | the staging bucket does not take that type: a HEIC photo, or an SVG sent as `image/svg+xml` instead of `text/plain` | for an SVG, stage it with a `.svg` filename and PUT with `Content-Type: text/plain`; otherwise convert it to PNG or JPEG and stage again |
| `finalize_upload`: larger than 5 MiB | the image is over the limit; the staged copy is gone | shrink it, then start again at `stage_upload` |
| `finalize_upload`: not a supported PNG, JPEG, GIF, WebP or vector SVG (vector SVG needs a .svg filename) | the bytes are another format, whatever the name says (a HEIC photo, a PDF), or an SVG was staged under another name; the staged copy is gone | stage an SVG again with a `.svg` filename; convert anything else to PNG or JPEG, then start again at `stage_upload` |
| `finalize_upload`: the .svg file contains raster bytes | a PNG or JPEG renamed to `.svg`; the staged copy is gone | stage it again under its real extension |
| `finalize_upload`: its metadata could not be read, with a reason starting `svg:` | the SVG holds a `<style>` block, an embedded `<image>`, a script, animation or a reference outside the file; the staged copy is gone | re-export it as plain shapes with inline fills, or render it to PNG, then start again at `stage_upload` |
| `finalize_upload`: its metadata could not be read | the file is damaged or unusual; nothing was published and the staged copy is gone | re-export it as a fresh PNG or JPEG and start again; if that fails too, tell the owner the reason after the colon and offer to report it to the team with `submit_support_request` |
| `finalize_upload`: nothing staged at that path | the PUT never landed, or the target expired | check the PUT answered 200, then stage and PUT again |
| `finalize_upload`: not a path stage_upload issued to you | the `staged_path` was changed | pass `staged_path` exactly as `stage_upload` returned it |
| `finalize_upload`: reading or downloading the staged upload failed | a storage error; the staged copy is still there | call `finalize_upload` again with the same `staged_path` |
| `finalize_upload`: publishing the image to cms-images failed | storage refused the clean image; the staged copy is gone | tell the owner the reason it gives; stage again only if it is temporary |
| a refusal not in this table, the same refusal again after its fix, or something the owner wants that no tool here offers | this surface cannot do it today | never tell the owner it cannot be done: say it is not supported here yet and offer to send it to the Carusela team with `submit_support_request` (see `../../club-orientation/references/asking-the-team.md`) |
