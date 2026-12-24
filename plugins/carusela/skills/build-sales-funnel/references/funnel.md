# Step 5: the Funnel

### 5. The Funnel

```
get_sales_funnel             { page_id }
list_funnel_followup_offers  { page_id, role?, page?, limit?, query? }
edit_sales_funnel_draft      { page_id, expected_draft_revision, expected_live_version, draft }
preview_sales_funnel         { page_id, expected_draft_revision, expected_live_version, draft }
publish_sales_funnel         { page_id, publish_page? }
rollback_sales_funnel        { page_id, target_version }
```

`get_sales_funnel` returns the current draft with its draft revision, the live version (0
when nothing is published), the primary offer, the offer's own single order bump, `repairs` and
every published version. `expected_draft_revision` is null when the page has no Funnel draft yet.

Before you save or publish:

- Use the revision the last save returned, or read right before saving. The first funnel save and a primary selection also move the Sales page's revision: read `get_sales_page` again before saving the page.
- Order bump and step texts are one line, without line breaks.
- Take a step's offer only from `list_funnel_followup_offers` with `role: "step"` and a bump's only with `role: "order_bump"`, read after the last commerce change.
- Read `get_sales_funnel` before publishing; with nothing staged there is nothing to publish.

The draft is `{ orderBumps, steps, thankYou, checkoutPresentationFormat, checkoutPresentation?,
metaSelection? }`, sent whole every time. Always send `checkoutPresentationFormat: 1`.
Keep `checkoutPresentation` and each bump's `card` and `bullets` exactly as the read has them unless
the owner asked to change them: leaving them out clears them. Send `metaSelection` only when the
owner asks to change the Funnel's pixel. Never send the read's revisions, digest, `upsellOfferId`,
`downsellOfferId`, `upsellContent` or `downsellContent`. The keys:

- `orderBumps`: 0 to 3 entries of `{ offerId, headline?, body?, control?, showImage?,
  showPercent? }` when the primary offer is a one-time course offer, and 0 or 1 entry when it is
  a membership offer billed monthly or yearly. A bump is paid inside the checkout, in the same
  charge as the primary offer. On a membership it is charged once, with the first charge (the first
  period, the trial verification charge, or on its own when the trial charges nothing), and never
  on a renewal. `headline` is up to 200 characters and `body` up to 2000. `control` is how the
  buyer adds the bump: `"button"`, `"checkbox"` or `"switch"`, default `"button"`. `showImage`
  shows the course picture and `showPercent` shows the saving as a percentage when there is one,
  both default true. A bump with none of `control`, `showImage` and `showPercent` keeps the
  earlier card (the offer name, the headline and up to three body lines as bullets); set
  `control` to draw the newer card.
  On the new checkout a bump may also carry `card` (`"box"` or `"row"`) and 1 to 3 `bullets` of
  `{ lead, rest }`, written from that bump course's own content under the rules below.
- `steps`: 0 to 12 entries of `{ id, offerId, content?, onAccept, onDecline }`, in the order a
  buyer meets them. `id` matches `^[a-z0-9-]{1,40}$`. `onAccept` and `onDecline` are another
  step's id or `"thank_you"`, never the step's own id, and no arrangement may let a buyer reach
  the same step twice. `content` is `{ headline?, body?, acceptLabel?, declineLabel?,
  timerSeconds?, pageSha256? }`, at most 200, 2000, 60 and 60 characters, and a timer of 30 to
  3600 seconds. A field left out falls back to copy derived from the offer.
- `thankYou`: `{ heading, body?, nextAction?, pageSha256? }`. `heading` up to 200 characters,
  `body` up to 2000, and `nextAction` is `{ label, href }` where `href` is a path on the club's
  site or an `https` address. For a paid primary course purchase, the course button remains:
  `nextAction` adds a second button, or coalesces into one with its label when the href is the
  same course page. For other primary purchases it replaces the club-home action. Without it,
  Carusela supplies the normal purchase-access action.

**The checkout page.** The checkout is `classic` (what buyers see today), `full`, which adds
what the course includes, a creator line, a picture, a help line, testimonials and a guarantee, or
`window`, a small payment window.
Every club can use `full` and `window`. Set `checkoutPresentation.template` to `"classic"`,
`"full"` or `"window"`, or add or fill its blocks, only when the owner asks; with none in the read
and no request, add none, and on a one-time primary say once in your summary that a fuller (`full`)
checkout page can be built on request. Never on a lead funnel. With no `template` in the read, the club's default applies
(`get_checkout_settings`). A monthly or yearly primary always shows the classic checkout: set no
template and tell the owner. The window shows only `image_url`, `creator_line`,
`pair_bump_offer_id` and the bumps: blocks already in the read stay as read (kept, not shown), add
no other block to it, and give a bump `card` or `bullets` only when the owner asks. The shapes and limits are in
the `edit_sales_funnel_draft` description. Every text is a fact from a source, and a block with no
source is left out:

- `included`: only when the primary offer is a course, 1 to 6 `{ lead, rest }` points from its
  curriculum (`get_sales_page` `authoring_context`, or `get_course_structure`) in the course's own
  words, `lead` about 45 characters. Never a result, a worth or a promise.
- `creator_line` from `authoring_context.instructor`; `image_url` only the course cover;
  `show_support: true` shows the club's support e-mail.
- `numbers_line` and `testimonials`: only from a public page of the owner's that holds them, with
  that page's address as `source_url` and every field word for word. `about` is what the page says
  the quote is about: `"this"`, or `"other"` with `other_label` the course's name from that page;
  when the page does not say, leave that testimonial out. `guarantee`: only the owner's own words. It shows only once the owner
  turns it on in the admin screen: tell them.
- `switches` (countdown, value line, guarantee, terms checkbox) and `stack_value_agorot` stay exactly
  as read: only the owner sets them, in the admin screen. While the guarantee is on, keep
  `guarantee` as read. No text states a worth, a saving, a countdown, terms or consent; the consent
  and payment terms on the checkout are fixed.
- When the bump that `pair_bump_offer_id` names leaves `orderBumps`, remove `pair_bump_offer_id`;
  set it only when the owner asks.

**A designed step or Thank You.** Before authoring the page, load `write-sales-pages` with
`page_type: "upsell"`, `"downsell"` or `"thank_you"`, matching the page. A Thank You uses shared
design guidance and keeps Carusela's receipt and purchase-access action; it does not borrow an
Upsell or Downsell copy framework. Render it on the server, or upload the owner-approved HTML
with `save_sales_funnel_page` (the same `page_id`, size limit and sandbox as a designed Sales
page). Put the resulting hash on the step's `content.pageSha256` or on
`thankYou.pageSha256`, keeping every other field of the draft. The page is shown above a fixed
Carusela bar: on a step the bar carries the price, the terms and the accept and decline buttons; on
the Thank You it carries the receipt and the button into the purchase. Design the page with that
bar under it, with no buy, decline, price or course controls of its own (see "What this skill
forbids" in `SKILL.md`). Video works as on a designed Sales page: mark each slot with
`data-carusela-video="<YouTube, Vimeo or Bunny URL>"` and an explicit size or `aspect-ratio`, and
Carusela draws its player over it on the buyer's page; the Funnel editor's preview marks the slot
instead. The frame grows to the page's full height and scrolls above the bar, so size full-screen
sections with `var(--carusela-viewport-height, 100vh)`, and expect a `fixed` or `sticky` element
to scroll away with the page. A hash this club never stored is refused with `page_not_found`.

**Upsell or Downsell is derived, not chosen.** A step reached only by declines is a Downsell;
every other step is an Upsell. Arrange `onAccept` and `onDecline` to get the shape the owner
wants, then check the kinds in the preview.

**Which offers the server accepts:**

- A step's offer costs more than 0 and is either a one-time course offer with no trial, or a
  membership offer billed monthly or yearly. It is not the page's primary offer, not the primary
  offer's own order bump and not one of this Funnel's Order bumps. The same offer on two steps is
  refused. `list_funnel_followup_offers` returns exactly the offers a step may use, with their
  real publication flags; pick from it.
- An Order bump needs a primary offer that is either a one-time course offer, which takes up to
  3 bumps, or a membership offer billed monthly or yearly, which takes 1. Any other primary
  takes none. The bump itself is a one-time course offer that costs more than 0, is not the
  primary offer, is not any step's offer and is not listed twice. When the primary offer allows
  instalments, the bump must allow instalments too, with a maximum at least as high. A membership offer
  never allows instalments (see the offer fields in `offers-and-commerce.md`), so this asks nothing of a membership's bump.
  `list_funnel_followup_offers` with `role: "order_bump"` returns exactly the offers that pass
  these rules for this page's primary offer, and none when the primary takes no bump. It ignores
  the bump count: on a membership it still lists every eligible offer, and a second bump is refused as
  `max_bumps_exceeded`.
- Unpublished offers may sit in a draft. Publication needs them published.

Check a candidate with `preview_sales_funnel` before you save it. It writes nothing and returns
what each Order bump state charges at checkout and, for every step, its derived kind, where
accepting and declining lead, the amount, the access it grants and the consequences. Then save
with `edit_sales_funnel_draft`.

When the owner asks for the Funnel and page to go live, `publish_sales_funnel` publishes the
**saved** Funnel and Sales page; `publish_page` defaults to true. For Funnel-only work, explicitly
pass `publish_page: false` to keep page edits private. It checks page readiness and capabilities
before writes, reads the Funnel's bindings itself, and refuses non-empty `repairs` or unpublished
Funnel products. External pages publish their entry record, not the remote website.

Read the separate `funnel` and `page` receipts, then `get_sales_funnel` and `get_sales_page`.
An error with `failed_step: "sales_page"` can leave the Funnel published while page publication
failed: report that partial result. Resolve the named page failure and retry with
`publish_page: true`; this can complete the page without restaging the consumed Funnel or adding
another Funnel version. Never claim both succeeded from the Funnel receipt alone. A returned
`public_url` describes a verified reachable hosted page; it is not supplied for an unreachable
page or proof of an external site's deployment. Tell the owner what buyers actually meet on
both branches and which page or activation steps remain open.

When the owner wants to walk the saved draft before it goes live, `confirm_sales_funnel_publish
{ page_id }` returns exactly what the publish would put live, both branches included, and writes
nothing.

To restore an older version, `rollback_sales_funnel` with a `target_version` older than the live
one restores it in one request, by appending it as a new version. A version whose follow-up offer
has since been unpublished is refused. Buyers already in a session stay on the version they
entered on. `confirm_sales_funnel_rollback { page_id, target_version }` walks that version first
when the owner asks, and writes nothing. A rollback has no repeat guard: a second identical call
appends the same version again.

A Sales page with no live Funnel cannot take buyers, hosted or external. When the owner wants no bumps and no
steps, publish a Funnel that is only a Thank You.
