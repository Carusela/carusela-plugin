---
name: write-emails
description: Write the copy for, lay out or fix a Carusela email campaign or series step so it reads like a personal letter - one idea and one action per email, a hook, a subject and preview that earn the open, then a 14px body, big bold 24-32 lines and short huge 40px lines, nothing in between, every line broken by hand to fit a phone, one idea per paragraph, bold link calls to action - and check it on phone and desktop renders before any test send. Use when the owner asks to write an email, build a newsletter or a sequence step, move an email from another mailing system, or says an email "looks flat" or "לא קריא בטלפון".
---

# Write emails that read well in Carusela

A Carusela email that reads well looks like a letter: short lines, white space, and a few big
lines the eye jumps to. This skill builds that layout from Carusela's own blocks, and checks it
on phone-width and desktop renders before the owner gets a test copy.

Packaged with this skill:
- `references/email-copy.md`: what to write: one idea and one action per email, the hook, the
  shape of a letter email, subject and preview text, a series, and Hebrew style. Read it before
  you write any words for the owner.
- `references/layout-rules.md`: the owner-facing rules, in Hebrew, with before and after
  examples. Show the owner the relevant rule when you explain a change.
- `references/series-templates.md`: when and how to fetch Carusela's licensed templates for a
  cart, launch, community launch, webinar or lead series, or a one-off letter (`get_email_method`).

## What this skill forbids

**Never schedule or activate mail to real people without the owner's yes to the recipient count.**
Drafts and edits of a draft email nobody. A test send goes to the signed-in account's own
confirmed address, or to up to three addresses on the club's test list (`test_recipients`: a
teammate's confirmed address or a test address confirmed in the sending settings); the server
refuses any other address and queues nothing. `schedule`, `activate`, and any save or edit of a step
in a series that is active, or paused with people already queued for that step, can reach
real people. They need `confirm_recipient_count`, and that number
comes from the owner, never from a guess. The yes covers the count shown at that moment: a
scheduled campaign counts its lists again when it sends, and contacts added later are reached by
it and by active series without a new count. Build, check, test, and schedule only when the owner
asks.

**Never change the owner's words without their yes.** When the owner gives the text, you choose
where lines break, which sentences become big lines and where paragraphs split. Rewording,
shortening a line so it fits, or cutting a sentence: propose it and wait for a yes. List
spelling mistakes and unclear facts for the owner, and fix them only after they agree. Never
invent a number, a result, a testimonial, a date, a deadline, scarcity or a discount.

**Never decide the advertising classification.** Whether the mailing is advertising is a legal
choice the owner makes. Leave `advertising` as the owner set it, or ask.

**Never send a test copy before the checks, and never report a check you did not run.** If a
check could not run, say which one and why.

**Never build a new email as imported HTML.** `body_html` with `html_layout: "imported"` keeps
another system's design and is read-only in the owner's builder. New and migrated emails are
built as blocks (`body_doc`).

**Never install anything without asking.** Explain what is missing and what it is for. If the
owner declines, use the fallback named in each check.

## The layout in numbers

These numbers come from Carusela's renderer, not from taste: a text block is 16px with line
height 1.7 unless it sets a size; `size: "small"` is 14px and `size: "large"` is 18px; an inline
`data-size` span gets the tighter line height 1.3 only from 24px up; a heading block is a fixed
21px (level 2) of plain text whose lines you cannot break; an email holds at most 60 blocks.

| Role | Block | Size |
|---|---|---|
| Body paragraph | `text`, `size: "small"`, `style: {align: "right", spacing: "normal"}` | 14 |
| Emphasis | a whole line in `<b>…</b>` inside the body | 14 bold |
| Key line (2 to 5 per email) | its own `text` block (`size: "small"`), `<span data-size="24"><b>…</b></span>` | 24 |
| Opening line | same, `data-size="28"`, at most two lines | 28 |
| Hero number or one short standout sentence | same, `data-size="32"` | 32 |
| Huge line: the most hooky word or few words of a part, often after 3 to 4 paragraphs; may repeat | same, `data-size="40"`, at most two lines | 40 |

Never 16, 18, 20 or 22 for a headline (so never `size: "large"`), never a `heading` block for a
hook line, never big and body text in the same block. No `data-color`, `data-highlight` or
underline for hierarchy, with one exception: the call-to-action line is blue, bold and underlined
(below), as in Carusela's own letters.

**Line length.** The renderer's text column is the window width minus 72px: 246px on a 318-wide
phone, 282px on a 354-wide one, 210px on the narrowest 282-wide one. Write to these targets
(characters per line, spaces included), then let the render decide, since glyph widths change
with the club's font and a `{first_name}` lengthens its line:

| 14 | 14 bold | 24 | 28 | 32 | 40 |
|---|---|---|---|---|---|
| 38 | 36 | 20 | 16 | 14 | 10 |

At 318 and 354 no line may wrap. At 282 a line may wrap, but never leaving one word alone.
Break every line with `<br>` at the end of a phrase. Never leave one word alone on a line, except
a big line that is one word on purpose, a short sign-off ("באהבה,<br>דנה."), the "נ.ב." label, and
a 14px line that is a whole one-word sentence on purpose ("למה?", "התוצאה?", "<b>תוצאה.</b>"): it
ends in a question mark, full stop, exclamation mark or colon, and the line before it ends a
sentence too. A word left over from a sentence that wrapped is never one of these.

**A block is one beat.** Put one to three short paragraphs of the same moment in a text block,
with `<br><br>` between them, the way Carusela's own letters are built: a long letter there runs
about 55 to 60 blocks. A big or huge line always gets its own block.

The rest of the shape:

- **Paragraphs:** one idea, one to four short lines.
- **Rhythm:** big and huge lines are where the eye lands. A huge line often comes after 3 to 4
  body paragraphs, carrying the most hooky sentence or word of that part, and may appear several
  times in an email. A longer run of short 14px paragraphs is fine when the story needs it, as in
  Carusela's own letters: place a big line where a sentence earns it, not by count. Between two
  big lines run three to seven short paragraphs: the 12.12 letter has 14 big lines in 58 blocks,
  with a median of 7 short paragraphs between two of them. A big line after every paragraph or two
  reads as a list of headlines, and check A notes it. Never two huge lines next to each
  other, never more than two big blocks in a row.
- **Numbers that prove something:** a 14px lead-in line, the number alone at 28 or 32, then a
  14px line after it.
- **Call to action:** one or two 14px lines saying why, then a line that is all link and bold:
  `<a href="https://…"><span data-color="blue"><b><u>להרשמה לסדנה מכאן &lt;&lt;&lt;</u></b></span></a>`:
  blue, bold and underlined, at most 36 characters (a 37-character one wraps on a 318-wide
  phone). The link is a block of its own, with the lines saying why in the block before it; only
  in the P.S. may one line sit above the link in the same block. The link text says what
  happens, never only "לחצו כאן". Ending in `<<<` is the recommended style (`>>>` in English). It
  may repeat in the P.S.
- **Subject and preview text:** short subject with the point first (an advertising mailing gets
  "פרסומת:" in front of it); the preview text adds to the subject instead of repeating it.
- **Personal greeting:** `{first_name|fallback}`, for example `{first_name|היי}`.
- **Signature:** a short text block (`באהבה,<br>דנה.`), then, if the owner has one, a signature
  `image` about 110 wide, `style: {align: "right"}`.
- **P.S.:** a text block opening `<b>נ.ב.</b><br>`.
- **Images:** an `image` block, centred, with `alt` describing it. A GIF or small image that lands
  a beat is 240 to 320 wide, about one per section, next to a big line; a screenshot that proves
  something is 480 to 560 wide. Important words stay in
  text, not in the image.
- **Letter emails go without the logo band:** `header_logo: false`, unless the owner wants it.
  Hebrew text is right-aligned (an English mailing: left); centre only a section header after a
  `divider`, as a centred `data-size="24"` bold line.
- **Voice:** follow the owner's voice from their earlier emails, singular or plural.
- **Punctuation:** leave it at the end of the sentence in the source; the render decides how
  mixed Hebrew and English look, not the editor.

## The order of a letter email

Carusela's own weekly letters to its list share one shape, read from the letters sent through
Carusela between 07.11 and 12.12.2026: no logo band, every text block `size: "small"` and
right-aligned, calls to action as bold link lines rather than `button` blocks, a sign-off with a
signature image, then a P.S. The two latest use the sizes above (a 28 opening, 24 key lines, a 32
turn, 40 huge lines); the two earlier ones used 20px lines and `heading` blocks, which this skill
replaces. The three latest (05.12, 09.12 and 12.12) open straight into short 14px paragraphs of a
scene and keep the big lines for later. Use this order as the default skeleton, and change it
only when the email needs it.

| # | Part | Blocks |
|---|---|---|
| 0 | Subject and preview | The subject is the hook itself, two to six words, often ending in "…"; the preview text is the story's next line and never repeats the subject |
| 1 | Opening | Straight into two to four short 14px paragraphs that put the reader in a scene (the subject carries the hook); a 28 opening line only when there is no scene to open on |
| 2 | The turn | One 32 line that flips what came before |
| 3 | The problem, shown | 14px paragraphs, a few short lines of dialogue, one centred GIF or image with `alt` |
| 4 | The problem closed | One 32 line |
| 5 | The answer, named | One 40 huge line that names the product or the idea |
| 6 | What it is, and the proof | 14px paragraphs with 24 key lines, an image, a proof line with its image |
| 7 | First call to action | A bold link line ending in `<<<` |
| 8 | What the reader gets | A 14px lead-in line, then a `benefits` block (one ✓ line per item) |
| 9 | Second call to action | After one more reason |
| 10 | Sign-off | The sign-off and the owner's name in one block, then the signature `image` about 110 wide, right-aligned |
| 11 | P.S. | `<b>נ.ב.</b>`, a short story or one more point in 14px, a 40 huge line, the last call to action |
| 12 | Offers (optional) | A `divider`, a centred bold `data-size="24"` lead-in, then one block per offer: its bold name, two or three lines, a link line |

A shorter email keeps the same spine: subject and preview, opening, one turn, the point, one call
to action, sign-off, P.S.
## Build a campaign

1. **Read what exists.** `get_email_campaigns` for drafts and recent sent emails. If the owner
   says "like the last one" and that one follows this layout, copy its block structure and change
   only the words.

2. **Get the words.** The owner's text, or a draft you write from the owner's facts and brief,
   with every open fact marked for them. A draft you write follows `references/email-copy.md`.
   For an email moved from another system, take its words
   and rebuild the layout: a flat copy of the old email is what this skill exists to prevent.

3. **Lay it out.** Split into paragraphs, pick the opening line, the 2 to 5 key lines and any
   number that proves something, break every line by the targets above, and build the blocks.
   Use short, meaningful block ids (`open`, `turn`, `cta`): clicks are counted per block id.

4. **Save a draft.**
   ```
   manage_email_campaign { club_id, action: "create", subject, preview_text, body_doc,
                           header_logo: false, name }
   ```
   `body_doc` is `{ "version": 1, "blocks": [ … ] }`.
   When the club has localization enabled, `create` also needs `content_locale` (the language the
   email is written in) and `audience_locales`: ask the owner, never guess. To change an existing
   draft, `edit_email_blocks { club_id, campaign_id, operations, expected_content_updated_at }`
   with the `content_updated_at` from your last read. A refusal on it means the owner edited the
   email in the builder since: read it again and redo your change on top.

5. **Run checks A and B** (below). Fix and save again until both pass.

6. **Send the test copy.** `manage_email_campaign { club_id, action: "send_test", campaign_id }`.
   It goes to the confirmed sign-in address of whoever connected this MCP session, which may be a
   team member rather than the owner; say which address. It is queued, not delivered: read its
   status with `get_email_campaigns` (this `campaign_id`) before reporting it as sent, and ask
   the owner to open it on a real phone.

7. **Report.** The draft name, block count, which checks ran and which were skipped, the
   screenshots, and every open question (spelling, facts, links). Schedule only when the owner
   asks, with their yes to the count `get_email_campaigns` gives.

## Carusela's templates for a series or a letter

For a cart, launch, community launch, webinar or lead series, or a one-off letter, Carusela may
serve licensed templates through `get_email_method`. Read `references/series-templates.md` and
fetch them before writing. If the tool is missing or refuses, write from this skill alone.

## Build a sequence step

A series step is not a campaign: `get_email_campaigns` does not show it. Use `get_email_series`
to read, `manage_email_series { action: "save_step", series_id, step_id, … }` or
`edit_email_blocks { series_id, step_id, … }` to write, `preview_email { series_id, step_id }` to
render, and `manage_email_series { action: "send_test", series_id, step_id }` for the test copy.
The test's status is on `get_email_series` for that step.

**An existing step can be live as soon as it is saved:** in an active series, and in a paused
one that already has people queued for that step. Treat every existing step that way: never save
there first and check after. Build the step's `body_doc`, run check A on it, and render it inline with
`preview_email { club_id, subject, preview_text, body_doc, include_html: true }` for check B.
For a test copy before it goes live, save the same content as a draft campaign, `send_test`
that draft, and delete the draft afterwards (with the owner's knowledge). Remove every `origin`
field from the copied blocks first, at every depth (columns included): a new campaign refuses
blocks that carry one. Keep the step's `content_updated_at` from your read, for the save. Only then save the step,
with the owner's yes to `confirm_recipient_count` and the current `expected_content_updated_at`.

## The checks before a test send

**A. Structure check.** Read the `body_doc` block by block: text blocks, callout boxes and the
blocks inside columns. A line is the text between two `<br>`s across its inline tags; its size
is the `data-size` around it (14 when there is none). A paragraph is a run of lines between two
`<br><br>`s. A block is big when every line in it is 24 or more, and huge when it is big and
holds a 40 line. Report each of these, with the block id:

- more than 60 blocks;
- a `heading` block (use a big text line instead);
- a text block whose `size` is not `"small"` (14px);
- a `data-size` other than 14, 24, 28, 32 or 40;
- big and body text in one block;
- a third big block in a row, or two huge blocks next to each other;
- a huge line over two lines;
- a line longer than its target in the line-length table, spaces included (14 bold is a 14px line
  that is bold all through);
- one word alone on a line, except where every line of the paragraph is one word on purpose, a
  short two-line sign-off, the "נ.ב." or "P.S." label, or a 14px one-word sentence as described
  under line length;
- a main call to action (a link ending in `<<<` or `>>>`) that shares its block with other
  text, before the P.S.;
- with three or more gaps between big blocks, a median gap under 3 short paragraphs.

Several huge lines are fine. Report what you found, or "structure OK".

**B. Render check.** `preview_email { club_id, campaign_id, include_html: true }` (or the series
or inline form above). It must answer `ok: true`, with empty `warnings` and no `still_to_fill`
(template placeholders and `placeholder.invalid` links still to replace). Save the HTML to a
temporary file and take screenshots at windows 282, 318 and 354 wide and at a 1000-wide desktop
(the email is 600 wide), with a headless browser the machine already has (Playwright, Chrome).
In each text block, take every line between two `<br>`s as one unit across its inline tags, and
count how many rendered rows it spans; more than one is a wrap. Then look at the screenshots:

- at 318 and 354 nothing wrapped; at 282 nothing wrapped leaving one word alone;
- on desktop three levels are clear (big lines, body, bold); if it reads flat, key lines are
  missing;
- the calls to action are bold links, the signature is in place, no logo band on a letter email.

If no browser is available and the owner declines installing one, say the visual check was
skipped and ask the owner to look at the "טלפון" and "מחשב" views above the email in the Carusela
builder before the test copy.

Remove only the temporary files this run created.

## When something refuses

| Answer | Meaning | Do |
|---|---|---|
| more than 60 blocks | one paragraph per block ran out | join two or three short body paragraphs in a block with `<br><br>`; never join big lines into body blocks |
| refused on `expected_content_updated_at` | the owner edited it in the builder | read again, redo the change on the new version |
| `still_to_fill` in `preview_email` | `[[…]]` or `placeholder.invalid` left | fill them from the owner's facts or ask; scheduling is refused until then |
| `content_locale` required | the club has localization enabled | ask the owner which language the email is in and who it goes to |
| `confirm_recipient_count` refused | the audience changed | tell the owner the new number and wait for their yes |
| `data-size` dropped in the render | a size outside 10 to 72 or an odd number | use 24, 28, 32 or 40 only |
