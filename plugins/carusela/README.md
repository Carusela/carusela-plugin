# Carusela for Claude Code

Manage your Carusela club from Claude Code. Ask Claude to build a course, change the club's
branding, prepare a sales page or move your mailing lists from Rav Messer.

## Install

```
/plugin marketplace add Carusela/carusela-plugin
/plugin install carusela@carusela
```

Enter both commands inside Claude Code. The plugin adds Carusela's MCP server,
`https://carusela.com/api/mcp`. On the first Carusela tool call Claude Code opens Carusela's
OAuth sign-in in your browser; approve it with your Carusela account. What Claude can do then
depends on that account's role in each club. Ask Claude to list your clubs and select the one you
want to work on.

The MCP server is not the only address involved. A file you upload from Claude Code goes from
your machine straight to the club's file storage at Supabase, through a one-time signed address
that Carusela issues, and links you ask Carusela to import make its server download them. The
sections below list these and the other places your data goes.

## The skills

| skill | when it fires |
|---|---|
| `club-orientation` | before the first write. The tool map, the three rings, and what the MCP does not do, with the door to use instead |
| `onboard-to-carusela` | a new owner, or "where do I start / what next": reads the setup state, answers product questions from `search_carusela_help`, routes to the right skill |
| `migrate-from-rav-messer` | moving from legacy Rav Messer or Rav Messer V2, with optional Schooler content and access |
| `seed-club-content` | importing or bulk-creating courses, recordings, tutorials, guides and agents |
| `brand-a-club` | colours, logo, favicon, social card, published in the same call |
| `gate-club-access` | deciding what each access tier reaches |
| `build-sales-funnel` | offers, coupons, a Sales page (blocks, a designed HTML page, or the club's own site) and its Funnel, live in the call the owner asks for |
| `write-sales-pages` | drafting sales, upsell, downsell and thank-you pages with the club's offer, approved business details and Carusela page layouts |
| `write-emails` | writing a mailing or a series step: the copy, the layout that reads on a phone, and the checks before any test copy |
| `audit-club-content` | after an import or before a launch: what is invisible and why |
| `tune-club-mentor` | making the club's AI assistant answer from the club's own material |

They fire from their descriptions, so in practice you say what you want and the right one loads.
You can also name one: "use audit-club-content".

## What your account can do

Carusela checks your role in the selected club. A call can return private club content and
personal data to Claude. For example, member lookups can return contact details and a purchase
lookup can return a member's name and payment status. Tool inputs and results can appear in your
Claude conversation. People with audit access can review club activity with `get_audit_log`.

- **Changes members see immediately.** `update_club_copy` publishes wording and mentor settings.
  `preview_design_change` publishes the design in the same call. Changing access or content
  visibility can affect existing members immediately. A community post is published at once and
  notifies members: a bell notice, and for a group post an email to the group's subscribers about
  ten minutes later. A member named with @ in a post may be notified too.
- **Drafts and publication.** Sales pages and funnels have draft and publish tools. Publishing a
  funnel also publishes its page by default. Offers, tiers and coupon changes can be staged and
  applied together. Deleting or archiving a coupon takes effect when confirmed. A funnel A/B test
  can start in one call, and ending it with a winner publishes that version immediately.
- **Email and imports.** Scheduling a campaign, activating a series or editing an active one, and
  sending member invitations need the recipient count you approved: a call without it sends nothing and returns the count. A scheduled campaign counts its lists
  again when it sends, so people added in between are included. Publishing a recording asks whether to notify members, and
  notifying sends them a bell notice and an email and adds a home page announcement. Publishing a draft course on a launched club
  asks the same. A course dated to open later notifies its
  holders when it opens unless that notice is switched off. For a Rav Messer mailing list, choose the source export and
  the destination club. You can upload the CSV through the club admin. Claude can then show the
  staged counts, rejection reasons and list changes. Activating that upload requires your approval.
  Activation sends nothing by itself, but the people it adds are then reached by campaigns already
  scheduled to their lists and by the club's active series, without a new recipient count.
- **Help questions and support.** A question the help cannot answer may be noted, as Claude sent
  it, on your Carusela support timeline, where the Carusela team reads it. A copy with email
  addresses, links and long numbers removed, club names removed where they can be told from ordinary words (best effort), and nothing about who asked, may also be
  offered to the team as a question to answer; a person's name is not removed from either. Before
  filing a support request, Claude shows you its title and description; filing sends them to the
  Carusela team, who are emailed the title with the club's name and address.
- **Payments.** An authorized account can request a refund for an existing purchase or subscription
  charge. Carusela records the request and sends it to the club's CardCom terminal for processing.
  A pending request still needs confirmation from CardCom. When CardCom confirms a refund of a
  membership's first period, the membership is cancelled and its access closed at once. For a
  subscription charge you choose whether the membership ends, and that choice applies at once,
  even while the refund waits for CardCom or if it fails. A paid purchase held for a
  signed-out buyer can be released to the account matching the email they typed. Members make
  purchases at checkout; no tool charges a member's card. Purchase lists also show PayPal
  purchases, which no tool can refund.
- **Images.** Carusela can generate a cover for a course or other supported content and attach it to
  that item, and for a course also the banner at the top of its course page, a second image that
  counts on its own. OpenAI makes the cover from the item's title and description and, when the club has
  one, its presenter photo, on the club's own OpenAI key or Carusela's, and it counts against the
  club's credits or a daily limit. Setting a presenter photo turns cover generation on and starts
  covers for the club's courses that have no card image, using the club's credits, without a
  separate count or approval. Creating a course or writing lesson content also starts covers for
  that course and its chapters when they have none, unless the call passes `generate_covers=false`.
  The club's AI mentor answers members with OpenAI, from the mentor instructions, FAQ entries and
  club material that Claude can edit.
- **The club's address.** The owner can move the club to a new address on the platform
  (`<label>.carusela.com`). The first call only shows the warning; the move happens on a second,
  confirmed call, and the old address keeps redirecting. A custom domain is not changed here.
- **Leads and lists.** People with member data access can read a funnel's leads, including email,
  name and phone, a course's members and finishers with their emails, and the club's mailing
  consent records. Course registration and cohort member lists, with names and emails, are also
  open to the club's operations seat, which has no other access to member contact details. The
  club owner can read the members of the club's mailing lists with their email addresses, and the
  owner and admins can download an audience as a CSV of addresses, names and account and lead ids. Adding someone to a
  list or tag can start an active email series for them; that also needs the approved recipient
  count.
- **Members and access.** Authorized accounts can grant or revoke course access for members,
  waive or require an entry payment, suspend a member, and change a member's email, which signs
  them out of every device, cancels their password and removes a Google sign-in, without a message
  to them. Imported members are created without an
  email to them. An inbound access link lets an outside sales system open member access with its
  token; Claude can create, update, rotate, disable and enable these links and reopen a revoked
  grant, but never sees a token.
- **Deletions.** Courses, chapter subtitles and images, lessons, quizzes (with members' answers), library items, events,
  groups, categories, announcements, mentor FAQ entries, cohorts, coupons, email templates, marketing
  images, draft campaigns, series steps, staged uploads, community posts and member comments can
  be deleted. Deleting a post also removes its comments, reactions, saves, attachments and poll,
  and takes back the points it earned. Some deletes, such as a lesson or a draft campaign, show
  what would go first and need a second, confirmed call; others, such as a staged upload or a
  series step (on an active series, with the confirmed recipient count), take effect in one call
  and cannot be undone.
- **Stopped mailings.** When the club's mailing was stopped, resuming it permanently cancels the
  one-off campaigns that were held and skips the people already waiting on a series step the
  stop held.
- **Mailing consent.** Importing contacts, activating an uploaded list or staged contacts records
  marketing consent on your own attestation that these people agreed at the source. Activation
  sends nothing by itself. Activating an upload also stores the names, phones and personal fields
  its rows carry.
- **What Carusela records.** Every tool call on a club, reads and refused calls included, is
  recorded in that club's audit log with the tool, the account, the time, whether it succeeded,
  any error with personal data removed, and the inputs Claude sent. Long text is cut to 300 characters and long lists to 20 items. Email
  addresses, phone numbers, ID numbers, passwords, tokens and first, last and full name fields are
  masked; other text, including a name written in another field, is kept. The log is kept, and people with audit
  access in the club can read it. A help search from an account with several clubs that names
  none is not in a club's log.
- **Usage analytics.** For each call Carusela sends its analytics provider, PostHog, technical
  details only: the tool name, the club, the client's name and version, how long the call took,
  the names of the inputs used and whether it failed, with the error type. No text that you or
  Claude wrote, no input values and no results are sent to PostHog, and Claude is not asked to
  describe your goal to PostHog. A support request you approve does carry what you were trying to
  do to the Carusela team.
- **Links Carusela fetches.** Importing media from links, adding a marketing image from a link,
  copying images from imported mail and staging media files make Carusela's server download those
  addresses. Attaching a video looks up its details at Bunny, Vimeo or YouTube. Importing or staging mailing
  contacts looks up each address's domain in DNS, never the address itself.

For a migration involving another source connection, choose the source account and what to copy
to the selected club. Files you choose to import go to Carusela, including any personal data
in the selected export. You can use an export from either version of Rav Messer. Moving mail and
series from Rav Messer reads the Rav Messer account you connected and passes each of its
connector's answers, message content included, unchanged through your Claude conversation to
Carusela, which keeps that mail as drafts and an archive. This plugin does not add Rav Messer's
connector: that route works only when it is already connected, on new Rav Messer (Live), and
otherwise single mailings and series steps move by hand. Uploading a file from Claude Code shows
Claude the one-time signed address the file is sent to. A migration import creates the members,
courses and records in the plan you approve. Their course access opens
when the owner adds the import to the club in the admin, where the owner chooses whether to send
access emails.

[Privacy](https://carusela.com/privacy) · [Terms](https://carusela.com/terms) · [MCP documentation](https://carusela.com/docs/mcp)

## Things about this surface worth knowing

- **Recordings, tutorials and guides join a category by carrying its exact name in `tags`**, not
  through a `category` field. Only groups, courses and AI agents have a real one. A near miss
  attaches nothing, so `manage_category list` reports a usage count per category and an empty one
  is visible immediately.
- **`tag` is printed on the card every member sees.** When moving courses from Schooler or another
  platform, the source id goes in `import_source` / `import_ref`, never in `tag` or `tags`.
  `seed-club-content` enforces this and `audit-club-content` finds the ones that got through.
- **`difficulty` is a closed set** on recordings, tutorials and guides: `מתחילים`, `ביניים`,
  `מתקדמים`, `כל הרמות`. Anything else is refused by name with the four values in the message.
- **The four library kinds have different create defaults.** A guide and an AI agent go live the
  moment they are created; a recording and a tutorial start as drafts on a launched club, and
  before Launch all four go live on create. All four accept `is_published` on create, so staging a batch nobody has reviewed means passing it explicitly.
