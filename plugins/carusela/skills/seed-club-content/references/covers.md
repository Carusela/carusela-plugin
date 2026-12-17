# Covers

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

A course has two images, and each is its own generation and its own credit. The card image
(`course_card`, `thumbnail_url`; `course_cover` is another name for it) is what course cards,
lists, the checkout and email show. The page cover (`course_page_cover`, `page_cover_url`, the
owner's "באנר לראש דף הקורס") is the wide banner at the top of the course page, and the page
shows the card image when it is empty. `generate_cover` draws the card image unless the call
passes `placement: "page_cover"`, which only a course takes, and its reply names the
`placement` and the `column` it wrote. Ask for the banner only when the owner wants one: it is a
second cover from the credit. If the call answers `cover_page_cover_unavailable`, the club's
image generation cannot draw a banner yet; nothing was generated or charged, and an image the
owner uploads still goes on `page_cover_url` through `manage_course`. `generate_missing_covers`
never draws a banner: a page cover is never missing, since the page falls back to the card.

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

A course or chapter whose automatic cover the owner deleted comes back in `removed_by_owner`, not
in `generated`: the run leaves it missing on purpose, draws nothing and spends no credit, and it
still counts in `remaining_missing`. Do not call the batch again for it. Tell the owner it was
skipped because they removed that cover, and if they want a new one, that is one `generate_cover`
call for that item, at one credit.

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
