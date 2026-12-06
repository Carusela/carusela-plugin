---
name: seed-club-content
description: Load a club's courses, recordings, tutorials, guides and AI agents through the Carusela MCP without losing fields or publishing things nobody reviewed. Use when somebody wants to import, migrate, bulk-create or restructure club content, or asks to turn an existing site, syllabus, video library or another course platform (Schooler or Teachable) into a club.
---

# Seed club content

## What this skill forbids

**Never invent content that has no source.**

If the syllabus lists a lesson and there is no recording for it, the lesson does not get a made
up video id, and it does not get quietly dropped either. Create it with the sources that exist
and say in the report which items had no video and why. A club full of dead players is worse
than a club with a gap the owner knows about.

**Never publish a batch before the owner has seen it, in a club that has already launched.**
There the create is a publication: members are in, and a course that appears while you are still
building it has been seen. Create, review, then publish. And publishing a course or a recording
there tells the members about it, so the owner also decides whether they hear about it: see
"Publishing tells the members" below.

Before Launch this does not apply, and following it anyway is the mistake. Nobody can reach a
pre-launch club, so a draft hides the import from the one person who wanted it, and the owner
watching the club fill up sees an empty screen. `manage_course` and `manage_library_item` publish
on create while the club has not launched; let them.

**Never publish a recording in a launched club without asking the owner whether to tell the
members.** Publishing a recording there is a message: every member its tier lets in gets a bell
notice and an email about ten minutes later, and `manage_library_item` also puts an announcement
banner on the home page. So `manage_library_item` (a create with `is_published: true`, or an
update that publishes a draft) and `set_content_visibility` (`is_published: true` on a draft
recording) refuse the write without `notify_members`, and the refusal says how many members would
be notified. That refusal is the question to put to the owner, not an obstacle to route around:
pass `notify_members: true` only when the owner said to tell the members, and
`notify_members: false` to publish quietly, with no notice, no email and no banner. A quiet
publish stays quiet if the recording is hidden and published again from the admin screens. The
result's `member_notice` says what went out: `bell_notices`, `emails_queued` and
`banner_announcement_id`. Hiding the recording before the emails leave withdraws the unsent ones.

**Never write a second copy because the first one refused a field.** A refused field means that
kind has no column for it. Find where the value belongs; do not create a different content type
to hold it.

**Never put another platform's id where a member can see it.** `tag` on a course, tutorial or
guide is the chip on its card and in its header, and `tags` on a library item are labels and
category joins. Every member reads them. `schooler:45334` in a tag is not bookkeeping, it is a
string printed on every course the club sells. This has already happened on a real club.

The source reference belongs in `import_source` (`"schooler"`) and `import_ref` (`"45334"`).
Check the tool's input schema in `tools/list`: where a tool accepts those two fields, use them;
where it does not yet, **do not store the reference in the club at all** and keep the mapping from
source id to new id in your report to the owner instead. A `tag` is only ever a short word a
member should see, like `חדש`.

## Order of work

1. `list_my_clubs`, `get_config`, `get_club_overview`. Know the club before writing to it.
2. Decide the shape on paper first: which courses, which chapters, what belongs in the library
   instead. Show it to the owner. Restructuring 70 lessons afterwards is many calls.
3. Create categories (`manage_category`) before the content that references them, including
   `scope: "agent"` before any AI agent: an agent is refused until its category exists.
4. Create content.
5. Publish and gate deliberately.
6. `audit-club-content`.
7. Generate covers for what still has none. See Covers below.

## Moving a club from another platform

For a Rav Messer move, start with [migrate-from-rav-messer](../migrate-from-rav-messer/SKILL.md). This section includes the V2 mail adapter steps it links to. For any platform move, decide first what is moving:

- **Content only** (courses, lessons, video links): the tools in this skill. Keep every source id
  out of member-visible fields, as above, and report the id mapping.
- **Members and their access too**: read `club-migration://contract` before any write. It is the
  flow built for a whole-club move: a session, a validated manifest, a plan the owner approves once,
  resumable batches. It asks for record hashes and file digests, so it needs a session that can run
  code (Claude Code with a shell). If you cannot compute what it asks for, say so to the owner
  rather than recreating members by hand, and offer to send it to the Carusela team with
  `submit_support_request` (see `club-orientation`, Asking the team) so they can help move it.
  A member export file needs no shell: see the next bullet.
- **A member export file** (CSV or Excel from Schooler, Rav Messer, Teachable or a spreadsheet)
  goes through the owner's upload in the club's admin, never row by row into `import_members` or
  `stage_migration_records`. The rows go from the owner's browser to the club without passing
  through the conversation, and the server hashes the manifest, so no shell is needed.
  1. `create_migration_session`.
  2. `get_migration_member_upload` with the `session_id`, then send the owner to its `upload_page`,
     where they pick the file, map its columns with a preview and save.
  3. Call it again once the owner says the file is saved. While rows are missing it says what to
     do; when every row is staged it answers a ready, hashed `manifest`.
  4. `validate_migration_manifest` with that `manifest` and `use_staged_records: true`, no `records`.
  5. `plan_migration_import`, then the owner approves the plan in the admin.

  A session holds one inventory, and saving a file replaces anything staged in it. Courses and
  lessons go in a separate session, which can start only after this one is finalized or cancelled:
  a club has one open session, and `create_migration_session` answering `created: false` returned
  that open one, so check what it holds first. Leave `source_namespace` at its per-session default
  (each member is then matched by email) unless the file's ids come from a named source account
  that a later import should match by. A member file records no mailing consent: mailing contacts
  go through `get_mailing_upload`, as below. If `tools/list` has no `get_migration_member_upload`,
  the club's server predates it: use the bullets around this one.
  `club-migration://contract` (`member_file`) has the same steps.
- **A large account** (people, memberships, fields and messages each count as a record) does not
  fit `validate_migration_manifest`'s one-request byte limit. Stage the records first with
  `stage_migration_records`: chunks of up to 5,000, each at its offset from 0, with the bundle's
  total as `record_count` on every chunk, until the answer says `complete: true`. Then call
  `validate_migration_manifest` with `use_staged_records: true` and no `records`. A chunk whose
  answer was lost is sent again exactly as it was; a position is written once, so that changes
  nothing. `restart: true` is the only way to replace what was staged. `get_staged_migration_records`
  and `get_migration_validation_items` page what the server holds and what validation reported.
  A bundle holds at most 50,000 records. For a larger account, do not split it yourself: stop and
  offer to send it to the Carusela team with `submit_support_request` (`kind: "feature_request"`,
  with the record counts), who will help them move it. Without that tool, the owner files it at
  `/admin/support` or writes to support@carusela.com.
  `club-migration://contract` (`large_bundles`) has the same steps.
- **A record refused with `migration_record_erased`** means the club erased someone on request while
  this session is open. `validate_migration_manifest` and `stage_migration_records` name the
  `source_uid` of the member record, or of a record that points at it. Remove that record, the
  records that point at it, every other member record with the same address, and what points at
  those, then validate again. A bundle already staged restarts with `restart: true`. Removing only
  the record named can leave another record of that address that imports and gets mailed. Never
  change the address, the phone or the source id to get past it. A record can be refused for a
  phone it shares with the person erased, so someone else may be in what you remove: tell the owner
  they can add that person by hand after the import. `club-migration://contract` (`erased_people`)
  has the same steps.
- **A newsletter list inside the export** stays on that manifest path: the owner's approval of the
  plan is its activation. A mailing list that arrives on its own (a Rav Messer export of contacts,
  lists and tags) goes through the owner's file upload, `get_mailing_upload` and its
  `upload_page`, never row by row through the conversation; a short list of a few hundred can use
  `import_mailing_contacts`, or `stage_mailing_contacts` in a club that already sends. See
  `club-orientation`.
- **Mail from Rav Messer** (single mailings and series), when this conversation can also call Rav
  Messer's own already connected MCP and the owner has authorized transferring these mailing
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
- **Payments never move.** No card numbers, CardCom tokens, Schooler credentials or active
  subscriptions go into Carusela by any path. A member's paid access in the new club comes from a
  fresh checkout; say that to the owner up front.

Before the first write, run `list_content` for the types you are about to create. A club that
already holds half of the import gets duplicates otherwise.

## Courses carry their lessons

`manage_course` takes `lessons` in the same call. Do not create a course and then add lessons
one by one; it is slower and the ordering is harder to get right.

- `chapter` on a lesson groups it. Lessons sharing a chapter name **consecutively** render as
  that chapter, so order matters more than the string does.
- Lessons are created in array order, so on a create, order the `lessons` array itself.
  `lesson_order` is for update only. It **must list every lesson id in the course** — a partial
  list is refused — and it cannot go in the same call as new lessons (entries without an `id`),
  whose ids do not exist yet: add the lessons first, then send `lesson_order` alone.
- A call that fails partway says so: its error lists what was already written, with ids, and
  the one `manage_course` update that finishes it. Send that update; do not repeat the call.
- On update, a lesson entry with an `id` updates; one without an `id` is appended.

Per lesson, the fields worth filling: `title`, `description`, `chapter`, `video_url`,
`resource_links`, `duration_label`, `min_tier_level`.

## `resource_links` is not JSON

Newline-separated `Label|https://url` entries. Not an array, not JSON.

```
מדריך ההתקנה|https://example.com/guides/install.html
code.visualstudio.com|https://code.visualstudio.com/
```

It exists on lessons, tutorials, recordings and AI agents. **Guides do not have it** — a guide's
links go inside its `sections` text.

## Video: let the provider fill it in

Pass a Bunny, Vimeo or YouTube URL as `video_url` and leave `thumbnail_url` empty. Lessons,
recordings, tutorials and AI agents all resolve the poster frame from the provider on write, and
lessons and recordings resolve the runtime too. A value you pass is never overwritten by that, so
only pass one if you mean to override.

## Images that are already online: one call

Covers that already sit at a public address, usually on the owner's previous platform, are not
downloaded and uploaded again. Send them all to `attach_media` with `action: "import_from_urls"`
and `images`, up to 20 per call:

```
attach_media  action: "import_from_urls"
  images: [
    { source_url: "https://old-platform.example/covers/course-1.jpg", image_surface: "course_cover",
      set_on: { kind: "course", id: "<course id>" } },
    { source_url: "https://old-platform.example/covers/ch-1.png", image_surface: "chapter_cover",
      set_on: { kind: "chapter", course_id: "<course id>", chapter_name: "<name exactly as its lessons carry it>" } },
    { source_url: "https://old-platform.example/covers/guide.jpg", set_on: { kind: "guide", id: "<guide id>" } }
  ]
```

The server fetches each image, strips its metadata exactly as `finalize_upload` does and
publishes it. With `set_on` it also sets it as the cover, so this replaces stage, PUT, finalize
and the `manage_course` / `manage_chapter` / `manage_library_item` update for each image.
`set_on.kind` is `course`, `chapter` (by `id`, or `course_id` with `chapter_name`), `guide`,
`recording`, `tutorial`, `event` or `group`. A lesson thumbnail or an AI agent image is not a
`set_on` kind: import without `set_on` and put the returned `public_url` on the row.

Read every item in `images` in the answer; each one stands alone and a failed one did not stop
the rest:

- `ok: true` with `set_on.applied: true`: done.
- `stage: "fetch"`: the address is private, internal, not https, redirects to another host, is
  larger than 5 MiB or did not answer. Get another address or the file itself and upload it with
  the steps below.
- `stage: "clean"`: not a PNG, JPEG, GIF, WebP or vector SVG (an SVG address must end in `.svg`),
  or its metadata could not be read. Convert it and upload it with the steps below.
- `stage: "apply"`: the image is published (`public_url` is in the item) but setting it failed,
  for example a chapter no lesson carries or a course organized with `save_course_structure`.
  The item's `set_on.set_manually` names the exact write; fix the reason first.

Repeating the call is safe: an image already published from the same bytes comes back with
`already_published: true` and is not uploaded again, so a call cut off halfway is simply sent
again.

## Uploading a file from disk

Use the file the owner chose and the direct upload checks in
[club-orientation](../club-orientation/SKILL.md#files-and-accounts).

To upload an image rather than reference a video, use the two calls that strip its metadata,
because a photo's GPS location would otherwise be public: `attach_media` with
`action: "stage_upload"`, a filename and the destination as `image_surface` (`course_cover`,
`chapter_cover`, `lesson_thumbnail`, `library_cover` or `agent_image`), then PUT the bytes to
the verified `upload_url` with the selected raster file's known image MIME type, or `text/plain`
for a vector SVG. Reject any extra header or conflicting Content-Type from stage. After a
successful upload, call `attach_media` with `action: "finalize_upload"` and the
`staged_path` stage returned, unchanged. Put the `public_url` finalize returns on the row, and
only then: nothing is published until finalize succeeds. The target is single-use and expires.

This takes PNG, JPEG, GIF, WebP and vector SVG up to 5 MiB; a HEIC photo is refused: HTTP 400 with `"statusCode": "415"` (`invalid_mime_type`) in the body. An SVG needs a filename ending in `.svg` and `Content-Type: text/plain`. A PUT with `image/svg+xml` instead is refused: HTTP 400 with `"statusCode": "415"` (`invalid_mime_type`) in the body. Finalize parses the SVG and publishes plain vector markup only. `upload_target` is
disabled: it refuses with "upload_target is disabled" and names these same steps.

`already_published: true` from finalize is a success: an earlier finalize published that file, so
use its `public_url`. A refusal from finalize has already removed the staged copy, except where
it says the read failed:

- **larger than 5 MiB**, **not a supported PNG, JPEG, GIF, WebP or vector SVG** (a HEIC photo or
  a PDF, whatever its name says), **its metadata could not be read**: shrink it, convert it, or
  re-export it as a fresh PNG or JPEG, then start again at `stage_upload`. If a re-export fails
  the same way, put the file and the reason after the colon in the report.
- **vector SVG needs a .svg filename**, in that same refusal: when the file really is an SVG, it
  was staged under another name. Stage it again with a `.svg` filename and PUT it with
  `Content-Type: text/plain`.
- **the .svg file contains raster bytes**: a PNG or JPEG renamed to `.svg`. Stage it again under
  its real extension.
- **a reason after the colon that starts with `svg:`**: the SVG holds something finalize will
  not publish, such as a `<style>` block, an embedded `<image>`, a script, animation or a
  reference to anything outside the file. Render it to PNG and start again at `stage_upload`.
- **nothing staged at**: the PUT never landed or the target expired. Stage and PUT again.
- **not a path stage_upload issued to you**: pass `staged_path` exactly as stage returned it.
- **reading or downloading the staged upload failed**: the staged copy is still there. Call
  `finalize_upload` again with the same `staged_path`.
- **publishing the image to cms-images failed**: report the reason it gives. Stage again only if
  that reason is temporary.

## The four library kinds do not take the same fields

One tool, one shape, four different field sets. An inapplicable field is refused by name rather
than dropped, so a refusal is information, not a failure.

| | recording | tutorial | guide | ai_agent |
|---|---|---|---|---|
| `video_url` | yes | yes | no | yes |
| `resource_links` | yes | yes | **no** | yes |
| `tags` | yes | yes | yes | **no** |
| `category` | **no** | **no** | **no** | **required on create** |
| body | `learning_points` | `steps` | `sections` | — |
| default `is_published`, launched club | draft | draft | **live** | **live** |
| default `is_published`, before Launch | **live** | **live** | **live** | **live** |

`steps` and `sections` are **update only**. Create the item, then update it with its body. That
is two calls per guide and there is no way around it today.

**The `is_published` row is a DEFAULT, not a rule.** All four accept the field on create, so a
batch nobody has reviewed is staged by passing `is_published: false` explicitly. Omit it and
before Launch all four go live; after Launch you get the per-kind row above, where a guide and an
AI agent go live the moment they are created and a recording and a tutorial do not. Publishing
a recording after Launch also needs `notify_members`, above.

The same split applies to courses. `manage_course` publishes a created course, and the lessons
created with it, while the club has not launched, and creates a draft afterwards. Its result says
which happened: `published: true|false` and `publish_default: "pre_launch" | "launched" |
"explicit"`. Read it rather than assuming, and put it in the report: "12 courses, published,
because the club has not launched yet" is the sentence the owner needs, and it is also the one
that tells them Launch will not publish anything twice.

## Categories: the trap

Only `courses`, `groups` and `ai_agents` have a real `category` field.

**Recordings, tutorials and guides join a category by carrying its exact name in `tags`.** So:

```
manage_category  scope: "recording"  name: "לייבים מלאים"
manage_library_item  kind: "recording"  tags: ["לייבים מלאים", "יום 1"]
```

The name in `tags` has to match the category name **character for character**. `"לייב מלא"`
against a `"לייבים מלאים"` category attaches to nothing, and nothing tells you. After creating
categories, check they are not empty — `audit-club-content` does this.

`scope: "recording"` is the shared pool for recordings, tutorials, guides and groups.
`scope: "course"` is the separate axis courses use. There is no third content pool.

**AI agents have their own category list**, a separate table: `scope: "agent"`. An agent's
`category` must name one of these exactly, and a fresh club has none, so `manage_library_item`
refuses every agent until you create one:

```
manage_category  scope: "agent"  action: "create"  name: "כלים"
manage_library_item  kind: "ai_agent"  action: "create"  title: "..."  category: "כלים"
```

A shared-pool category with the same name does not count: the agents page never reads it.
`scope: "agent"` also supports `list`, `rename` (it moves every agent carrying the old name),
`delete` (confirm first, like the other scopes) and `reorder` with every agent category id in the
new order. `reorder` works for this scope only.

## `difficulty` is a closed set

Exactly four values, on recordings, tutorials and guides:

```
מתחילים · ביניים · מתקדמים · כל הרמות
```

Anything else fails with a raw Postgres constraint name. `"בינוני"` and `"מתקדם"` are both
wrong and both look right.

## Publishing and ordering

`set_content_visibility` handles `is_published`, `min_tier_level`, `is_featured` (recordings
only) and `order`. Publishing a draft course or recording with it in a launched club needs
`notify_members: true|false`, exactly as with `manage_course` and `manage_library_item`; this
tool writes no banner.

`order` is **whole-collection**: it must contain every id in that collection, in the order you
want. A partial list is refused. One call with the full list sets the order; you do not order
items one at a time.

Groups have no published state at all. `is_private` is their only visibility axis.

## Publishing tells the members

In a club that has launched, the first publish of a **course** rings every member the catalog
shows it to with a bell notice, and emails the members it opens for about ten minutes later. The
first publish of a **recording** sends every member its tier lets in a bell notice and an email,
and `manage_library_item` also adds a home page banner. So `manage_course`,
`set_content_visibility` and `manage_library_item` take `notify_members` on any write that
publishes a draft course or recording:

- **Omitted**, the publish is refused before anything is written, and the refusal says how many
  members would be rung and mailed. That is the number to show the owner.
- **`true`** tells them. **`false`** publishes quietly: no new-course notice, no email, and it stays
  quiet if it is later hidden and published again from the admin screens.
- The result's `member_notice` says what was sent: `bell_notices`, `emails_queued`, and for a
  course `announced_at` (a course hidden until a later date is announced when it opens) and
  `course_opened_notice_at`.

Ask the owner which they want, once per batch, and never guess `true`. A quiet publish does not
silence everything: a course dated to open later still sends the members who hold it a "course
opened" notice at that moment while its `notify_on_release` is on. When the owner wants that
silent too, set `notify_on_release: false` in `manage_course`'s `schedule`.

Before Launch nobody is told and nothing asks: publish as above. A club whose server does not
have the course choice yet publishes a course the old way and tells its members: `set_content_visibility`
answers that `notify_members` applies to recordings only, and a `manage_course` publish comes back
without `member_notice`. Ask the owner before publishing a course there, and say in the report
that the members were told.

## Open dates

Content that opens on a date or day by day is a release schedule, set **after** the course and its
lessons exist. Their ids are in the `manage_course` result. Send one call:

```
manage_course  action: "update"  id: <course>
  schedule: {course: {schedule_mode: "member_start"},
             sections: [{id: <week 1>, release_offset_days: 0}, {id: <week 2>, release_offset_days: 7}]}
```

- **A drip by days** since each member joined is `member_start`. Day N is `release_offset_days` N - 1.
- **Fixed dates** are `dates`, with `release_at` as an ISO time carrying its offset.
- A freshly imported course has nothing open to members yet, so the call saves without a
  confirmation.
- `gate-club-access` explains the modes, what members see before an item opens, and the
  `confirm_relocked_members` step for a course members already use.

## Covers

Once content is created and reviewed, whatever still has no cover image is the last thing to
close. Two tools do this: `generate_cover` makes one item's image, `generate_missing_covers`
walks the whole club.

Check the tool exists first. If `generate_missing_covers` is not in `tools/list`, the club is on
an older MCP version that does not have it. Say so and skip this step entirely; do not try to
fake it with `generate_cover` in a loop. If the owner wants the covers anyway, send them to the
cover studio in the admin (ניהול > הגדרות > AI ויצירת תמונות), which fills the same list of
content with no cover that `generate_missing_covers` would; offer a request to the Carusela team
only for what the studio does not do.

Generation runs on the club's AI key, which is Carusela's unless the owner has set their own in
admin > integrations. On Carusela's key each cover counts against the monthly cover credit of the
club's package; on the club's own key, or with no credit, against the club's daily cover limit.
Every generation is recorded as AI usage.

Start with a dry run. Its `club_launched` field decides everything below:

```
generate_missing_covers  dry_run: true
```

**Before Launch, ask once for the whole backlog.** A club with no covers is a club of grey cards,
and there is nobody to show them to yet. Tell the owner how many items have no cover and that
each one uses the package's cover credit, and on their yes close the backlog:

```
generate_missing_covers  limit: 5
```

Five is the default pre-launch, because a cover takes ten to twenty seconds and a batch has to
come back. Keep calling it until `remaining_missing` is 0 or it stops on a refusal, and report
each batch as it lands (generated, skipped, how many are still missing) with the club's URL, so
the owner watches the cards fill in instead of waiting for a final count.

**After Launch, ask once.** There the covers are appearing in front of members and the spend is a
decision somebody should make on purpose. Tell the owner how many items have no cover and what it
costs, ask, and generate nothing until they say go. Then the same loop, at whatever `limit` they
agreed. `manage_course` also registers missing covers for a course and its chapters when it creates
the course or writes lesson content, so after Launch pass `generate_covers: false` on those calls
until the owner says go.

A batch can end on `stopped_reason` before it runs out of items:

- **`cover_generation_disabled`**: the club switched this off. Point the owner at
  admin > integrations > cover generation and stop; nothing else here turns it back
  on except setting a presenter photo, which does and starts covers on the club's credits.
- **`openai_key_missing`**: the club has no AI key it can use. Carusela's platform key normally
  covers this, so seeing it means the club is set to use its own and has not got one on file. The
  owner either clears that setting or adds their key in admin > integrations. There is nowhere in
  MCP to hold a key, so this is not something to retry.
- **`cover_daily_limit_reached`**: the club's daily cap for the day is spent. Tell the owner how
  many items are still missing a cover, and that they can either come back tomorrow or raise the
  limit in the same admin > integrations screen.
- **`presenter_image_not_in_bucket`** and **`presenter_image_unreadable`**: the club has a
  presenter photo set, and it is not a file this club can read: a URL from somewhere else, or an
  upload that did not land. Every remaining cover would fail the same way, which is why the run
  stops rather than producing a backlog of images without the person who is supposed to be in
  them. The owner re-uploads the photo in the club's first-run step or in admin > integrations;
  do not clear the setting to get past it.

Every one of these is the owner's call, not a bug to route around. Report the stop, name the
fix, and move on to closing out the rest of the report.

## Report honestly

At the end, say how many of each type, how many published versus draft **and why**. Before
Launch the answer is "published, because the club is not live yet", and an owner who is not told
that will assume somebody has already seen it. After Launch, say for every published recording
whether the members were told, from `member_notice`: how many notices and emails, and whether a
banner went up. Say what was gated to which tier, and **what had no source**. If a category came out empty, say so rather than letting the owner find it.
