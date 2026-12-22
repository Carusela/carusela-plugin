---
name: seed-club-content
description: Loads courses, recordings, tutorials, guides and AI agents into a Carusela club without losing fields, and says before each create which kinds go live at once. Use when someone says "import my course", "migrate from Schooler", "bulk-create lessons" or "turn my syllabus into a club".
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
building it has been seen. Create, review, then publish. Guides and AI agents need care:
`manage_library_item` makes them live the moment they are created unless the create passes
`is_published: false`, so pass it there. And publishing a course or a recording
there tells the members about it, so the owner also decides whether they hear about it: see
`references/publishing-and-schedule.md`, "Publishing tells the members".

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
`notify_members: false` to publish quietly, with no notice, no email and no banner (a course
publishes quietly only on a server with the course choice; see
`references/publishing-and-schedule.md`). A quiet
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
7. Generate covers for what still has none. See `references/covers.md`.

## Moving a club from another platform

For a Rav Messer move, start with [migrate-from-rav-messer](../migrate-from-rav-messer/SKILL.md). The V2 mail adapter steps it links to are in `references/rav-messer-mail.md`. For any platform move, decide first what is moving:

- **Payments never move.** Card details and active subscriptions stay on the old platform and
  go into Carusela by no path. A member's paid access in the new club comes from a
  fresh checkout; say that to the owner up front.

Before each create, tell the owner which of these go live at once.

Before the first write, run `list_content` for the types you are about to create. A club that
already holds half of the import gets duplicates otherwise.

## Courses carry their lessons

After Launch, pass `generate_covers: false` unless the owner agreed to spend cover credit
(`references/covers.md`).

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
a recording after Launch also needs `notify_members`, see `references/publishing-and-schedule.md`.

The same split applies to courses. `manage_course` publishes a created course, and the lessons
created with it, while the club has not launched, and creates a draft afterwards. Its result says
which happened: `published: true|false` and `publish_default: "pre_launch" | "launched" |
"explicit"`. Read it rather than assuming, and put it in the report: "12 courses, published,
because the club has not launched yet" is the sentence the owner needs, and it is also the one
that tells them Launch will not publish anything twice.

## Report honestly

At the end, say how many of each type, how many published versus draft **and why**. Before
Launch the answer is "published, because the club is not live yet", and an owner who is not told
that will assume somebody has already seen it. After Launch, say for every published recording
whether the members were told, from `member_notice`: how many notices and emails, and whether a
banner went up. Say what was gated to which tier, and **what had no source**. If a category came out empty, say so rather than letting the owner find it.

## Where the rest lives

Read the matching file before the work it names; each is one level down in this skill's `references/`.

| Case | File (read when ...) |
|---|---|
| Moving members, a large account, an erased-person refusal, or a newsletter list inside an export | [references/migration-routes.md](references/migration-routes.md) (read before any member or migration write) |
| Moving mail from Rav Messer (single mailings and series) | [references/rav-messer-mail.md](references/rav-messer-mail.md) (read before the first `stage_rav_messer_mail_part`) |
| Covers that already sit at a public address, or an image from disk, and every upload refusal | [references/images-and-uploads.md](references/images-and-uploads.md) (read before `attach_media`) |
| Categories for recordings, tutorials, guides or agents, and the `difficulty` values | [references/categories-and-difficulty.md](references/categories-and-difficulty.md) (read before creating library items or categories) |
| Publishing, ordering, telling members, and release schedules | [references/publishing-and-schedule.md](references/publishing-and-schedule.md) (read before any publish or `set_content_visibility` call) |
| Generating covers, and why a batch stopped | [references/covers.md](references/covers.md) (read at step 7 of the order of work) |
