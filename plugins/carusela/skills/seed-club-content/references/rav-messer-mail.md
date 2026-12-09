# Moving mail from Rav Messer

## Connecting Rav Messer's MCP

The steps below need Rav Messer's own MCP connected in this conversation, beside Carusela's. Help
the owner connect it before you start:

- It works only on new Rav Messer (Responder Live, signed in at cp.responder.live). Old Rav Messer
  has no MCP: its mail and series are a gap in [migrate-from-rav-messer](../../migrate-from-rav-messer/SKILL.md).
- First the owner signs in at cp.responder.live with the account the mail is in, not a separate
  Rav Bot account. On the home page: "רב מסר ♥ AI", then "ה-MCP הרשמי", then the connect button.
  That screen stays open until the connection is done.
- Then, in the same browser and the same browser profile, they add the connector at
  `https://ai.responder.live/mcp` and press Connect: in claude.ai, Settings → Connectors → Add custom
  connector; in Claude Code, `claude mcp add --transport http rav-messer https://ai.responder.live/mcp`,
  then `/mcp`. The browser that Claude Code opens has to be the one signed in to Rav Messer.
- Rav Messer then shows an "אישור גישה" screen. If it never appears (the link lands in the Rav Bot
  screen, or nothing comes back to Claude), the connection is failing at Rav Messer, and only
  Rav Messer support (03-717-7777) can fix it. Carusela needs no setting for this connection. Don't
  have the owner keep retrying.
- Until it is connected, single mailings and series steps can be moved by hand. The owner copies
  an email's HTML from Rav Messer's editor (the source code view) and you save it as a draft with
  `manage_email_campaign`, or as a series step with `manage_email_series` `save_step`, passing
  `body_html` with `html_layout: "imported"`. The series' trigger and each step's delay are set by
  hand, and no recipient's place in a series moves. The images in that HTML still load from Rav
  Messer: if `copy_imported_mail_images`' description names campaign drafts and series steps, call it
  once the mail is saved; otherwise tell the owner to keep the Rav Messer account until the images
  are replaced.

## Moving the mail

- **Mail from Rav Messer** (single mailings and series), when this conversation can also call Rav
  Messer's own MCP, connected as above, and the owner has authorized transferring these mailing
  and series records from the named source account to the selected Carusela club. Each service
  uses its own sign-in. Keep source credentials out of imports. Never build `mail_series` or `mail_messages` records yourself, and never
  rewrite, summarize or reformat a Rav Messer answer: pass each one on as it came, and the server
  builds the records. The mail takes a session of its own: a session that already holds other
  import work (a member file, a bundle, a connected import, staged mailing rows, draft offers or
  media) refuses it.
  1. `create_migration_session`, for the mail alone. A club has one open session, and an answer of
     `created: false` returned that open one: check what it holds, and finish it, or cancel it with
     `cancel_migration_session` once the owner agrees, before you send any mail. If it is refused
     because another admin holds the open session, tell the owner.
  2. Rav Messer's `get_account`: keep its account id for step 6.
  3. Rav Messer's `list_series`, once. Its answer goes to `stage_rav_messer_mail_part` with
     `kind: "series"` and `source_key: "all"`.
  4. Rav Messer's `list_messages` from offset 0, page by page, until a page holds fewer than its
     limit. Each page goes with `kind: "messages_page"`, its offset as text in `source_key` (`"0"`,
     then each page's offset plus its count), and the limit it was asked with as `page_limit` (at
     most 1000). `page_limit` goes with a `messages_page` and nothing else.
  5. Rav Messer's `get_message`, with `message_id` as a number, for every message a page lists and
     for every `message_id` a series' send step names in `list_series`' `logic_json`.
     `list_messages` does not list a series' messages, so take those ids from `logic_json`. Each
     answer goes with `kind: "message"` and the id as `source_key`.
  6. `finish_rav_messer_mail_upload` with the `session_id` and the account id. Once it has answered
     a manifest, calling it again is safe while the session is still a draft: it rebuilds the same
     records from the same parts. After that it answers `session_not_draft`. When it answers
     `staged: false`, read `unsealed` and `next`:
     - `unsealed: false`: the session already holds an inventory staged from these parts, and
       nothing in them can change. Cancel the session with `cancel_migration_session` once the
       owner agrees, and send the mail again in a new one.
     - For a missing or unreadable document, match its kind and ID against the selected source's
       series, message pages and message IDs from steps 2 to 5. Restage that source document.
       Remove a document sent by mistake or a page past the end of the list with `discard_rav_messer_mail_document`, and
       call it again. The answer lists the first 50 problems; `problem_count` has them all, so call
       it again until none is left. A document that is unreadable, or whose answer had `status` false, is asked
       of Rav Messer again and sent from part 0 with `replace_document: true`.
     - A record cannot be imported (Rav Messer's own content that a mail record cannot hold):
       sending it again gives the same result. Tell the owner which messages the problems name,
       and how many in all (`problem_count`: the answer lists the first 50).
     - A `reason` and no problems (`mail_snapshot_empty`, `no_importable_mail`, or
       `too_many_records` when the mail makes more records than one session holds): nothing was
       staged, and the server has discarded the upload, so sending it again gives the same answer.
       Tell the owner what `next` says, including each series `coverage` sets aside, and stop.
  7. `validate_migration_manifest` with the `session_id`, the `manifest` it answered and
     `use_staged_records: true`, then `plan_migration_import`. The rest is the contract's
     workflow: the owner approves the plan in the admin.

  Send each answer's text unchanged, cut into parts of about 30,000 characters, with `part_index`
  from 0 and the same `part_count` (at most 256) on every part: the parts joined in order must be
  the answer exactly. A part whose answer was lost is sent again as it was, and the same part again changes
  nothing. To send a whole document again, send its part 0 with `replace_document: true`. Do not
  send a Rav Messer answer whose `status` is false: ask Rav Messer again. A session holds at most
  4,096 parts and 32 MiB, and one message at most 2,000,000 characters: a message over that cannot
  be imported, so tell the owner which one. Once finish has answered a manifest, the upload is
  sealed and takes no more parts: to change it, cancel the session and send the mail again in a
  new one.

  Tell the owner what they get. The mail lands as drafts and an archive, and nothing is sent to
  anyone. A single mailing Rav Messer counted as sent is kept as sent. Rav Messer gives no subject
  for a series' message, so each series step takes its step name as a draft subject, marked for the
  owner to check before the series runs. No screen shows the imported mail yet, so do not send the
  owner looking for it: once the import is done, show it yourself. `get_imported_mail` lists the
  series and messages (with a `series_id`, one series' steps in order; with a `message_id`, one
  message and what the import took out of its body), and `preview_email` with
  `imported_message_id` renders an imported email. A message whose findings include
  `subject_from_step_name` is one whose subject the owner should check. The imported emails still
  load their images from Rav Messer's servers, which stop serving them once the club leaves: call
  `copy_imported_mail_images` until `done` is true (each call works through up to 10 emails). Then tell
  the owner which images could not be copied, so they can replace them: `get_imported_mail` lists each
  email's `image_finding_codes`, and only for an email that has some, `get_imported_mail` with its
  `message_id` gives `image_findings` (each a code and the image's host; `imported_image_findings` in a
  preview). `retry_failed` makes one more pass over the failed images: call it again with `after_id`
  set to the answer's `next_after_id` (omit it when that is null) until `done` is true. If `tools/list`
  has no `copy_imported_mail_images`, the club's server predates it: say the images still come from
  Rav Messer for now. If `tools/list` has no `stage_rav_messer_mail_part`, the club's server
  predates it: say so, and offer to send the move to the Carusela team with
  `submit_support_request` rather than recreating the mail by hand.
  `club-migration://contract` (`rav_messer_mail`) has the same steps.
