---
name: build-sales-funnel
description: Builds and publishes a Carusela Sales page and Funnel (order bumps, upsells, downsells, thank-you, A/B tests) and stages and applies offers and coupons. Use when someone says "set up a sales page", "add an upsell", "create a coupon", "sell my course" or "roll back the funnel".
---

# Build a sales funnel

## What this skill forbids

**Never put live what the owner did not ask for.** These tools change what a buyer meets, and
each one applies in the call itself: `apply_commerce_changes`, `publish_sales_page`,
`rollback_sales_page`, `publish_sales_funnel`, `rollback_sales_funnel`,
`start_sales_funnel_experiment` and `end_sales_funnel_experiment`. There is no token and no draft
to approve, though a tool can refuse and name what it needs first (a draft course that would
notify members, an owner-only field). The owner asking for the change is the approval, so when they asked
for the page to go live, publish it in the same turn; do not stop to ask "should I publish?". When
the request does not say whether it goes live ("build me a funnel", "תבנה לי דף מכירה"), never end
on a silent draft: finish the whole build in the same turn, then end with the preview link and one
yes-or-no question, whether to put it live now, and publish in the next turn on a yes. When
the request leaves a price, a coupon or a test's winner open, ask for that value: a price you
invented is a price a buyer pays.

**Never send `confirmation_token`.** No tool accepts it now. A tool that receives it refuses the
call, names the retired argument and says to call again without it after reading the current
state.

**Never use `preview_commerce_changes` or `confirm_sales_funnel_experiment` as a step.** Both write
nothing and answer only with the call to make next. Call `apply_commerce_changes`,
`start_sales_funnel_experiment` or `end_sales_funnel_experiment` directly.

**Never stage or publish again because a repeat was refused.** A call that arrives twice meets
what the first one already did: `already_live`, "nothing staged to publish", a draft no longer
staged at that revision, a test that is already running. Read `get_audit_log` and the current
state; act again only when the owner wants a further change.

**Never promise a buyer can pay before `get_commerce_readiness` returns
`can_publish_paid_offers: true`.** `status: "ready"` checks the terminal, not the required support
email. The club's
CardCom terminal is connected by a person, by hand, at `/admin?tab=payments`. Never ask for
terminal credentials and never send them through MCP. Everything in this skill can be drafted
while the terminal is missing; nobody can pay until it is connected.

**Never mix the two page kinds, and never author topology.** A Sales page is either built from
the blocks `get_landing_page_catalog` returns (no colours, CSS, class names, raw HTML, scripts or
iframes inside a block; the page follows the club's published brand on every render), or it is
one designed HTML page the owner wants, uploaded whole and shown in a sandbox (see `references/designed-page.md`, "A designed
page"). A designed page is the draft's only block. A Funnel is a list of Order bumps, an ordered
list of steps and a Thank You; the server derives the graph, the node ids and whether each step
is an Upsell or a Downsell.

**Never draw buy, decline or price controls into a Funnel step's or the Thank You's HTML.**
Carusela draws the price, the terms and the only accept and decline buttons on every Upsell and
Downsell step; on a designed step they sit on Carusela's bar under the page, and only that bar can
charge the buyer or move them on. A button drawn inside the page does nothing and puts a second,
dead set of buttons above the real ones. The owner's wording for the two buttons goes in the
step's `content.acceptLabel` and `content.declineLabel`. The Sales page is the opposite case: there
the buy buttons are yours to draw and mark (see `references/designed-page.md`, "A designed page").

**Never duplicate the Thank You's way into the course.** For a paid primary course purchase,
Carusela keeps the course-access button. `thankYou.nextAction` adds a second action, or uses one
button with its label when its href is that same `/courses/<id>` destination. For other primary
purchases, `nextAction` replaces the way back to the club. Leave it out unless the owner named
another destination. On a designed Thank You these actions stay on Carusela's bar, so the HTML
draws no course button or link of its own. A link to a club path (`href="/invite"`) leaves the
funnel in place of the page; any other link opens a new tab that keeps the page's sandbox and has
no member session.

**Never show the owner a page from a copy on their machine.** Look at every page inside Carusela
and send the owner there: the Sales page at its `admin_url` (from `get_sales_page` or
`preview_sales_page`; null while the club has no address yet) and at its `entry_url` once it is
live, and every step and the Thank You in the Funnel editor's preview at `admin_path` (from
`get_sales_funnel` or `preview_sales_funnel`), a path on the club's own address that shows the
saved draft, so save with `edit_sales_funnel_draft` first. Check the checkout target, videos and
funnel bar in that hosted preview before reporting what worked.

**Never send half a document.** Both `edit_sales_page_draft` and `edit_sales_funnel_draft`
replace the whole draft. A step whose `content` you leave out loses its authored copy, and an
empty `steps` list removes every step. Read first, change what you mean to change, send all of it.

## Who can do this

The owner or an admin of the club. Almost every tool here needs the `commerce` or
`design_publish` capability, and only those two roles hold them. A content editor can read a Sales
page, validate a draft and save one (`get_sales_page`, `validate_sales_page_draft`,
`edit_sales_page_draft`), and nothing else here. When a tool answers that the account's role does
not carry a capability, that is the answer: a person with that seat does it.

## The first calls

```
list_my_clubs             -> which club, and the id for every later call
get_commerce_readiness    -> can this club take money yet, and if not, why
get_commerce_catalog      -> courses, member tiers, offers and coupons, drafts included
get_course_offers         -> one course's offers, its course page price, and where each sells
list_sales_pages          -> what already exists, and every page id
get_landing_page_catalog  -> the closed block vocabulary a page is built from
```

All read-only. `get_commerce_catalog` pages with `offset` and `limit` (up to 100).

Before creating a page, look for one the owner started and never published:
`list_sales_pages { filter: "draft" }`. When one sells the same product, ask in one line whether to
finish it instead of starting over. An unfinished funnel is usually one publish away.

## The flow

A request for a funnel is one run through the steps below: you write every page and all of the
copy, and stop only for a value the request left open, such as a price, asked once for all of them
rather than step by step.

Hebrew is the club's language. Every word a buyer reads (offer names, headings, button labels,
the Thank You) is written in Hebrew unless the owner says otherwise.

When the owner chooses USD, offer English for members as an option. Keep working on the funnel
whether they accept or decline. USD and English are independent: use the offer's currency
(Carusela/carusela#11908) and the language the owner requested for the page.

Read `language_experiences` in `get_config`. If it is missing or disabled and the owner asks to
enable English, use `set_member_languages` with `enabled: true`. Add `default_language: "en"`
only if they also want English as the default. The call publishes the pending design draft too. If `get_config` shows a pending draft, say it will go live too and get a yes first.
If `published: false`, explain `to_prepare` and whether the tool saved a draft. The owner can
prepare the English home in the home editor, add English home blocks or publish content for
English members, and save English terms and privacy under `/admin?tab=legal`. Retry once the
missing item is ready. This does not translate content, change the price or switch the Hebrew admin.

### 1. Readiness

`get_commerce_readiness` returns `status`: `ready`, `not_connected` (connect CardCom in the
payments tab), `not_synchronized` (connected, but the club's selling state is out of step; check
the existing connection in the admin) or `unknown` (the check could not be completed; retry it).
`can_prepare_drafts` is always true. `can_publish_paid_offers` requires both `status: "ready"`
and `support_email_set: true`. If the support email is missing, ask which address buyers should
use for support and cancellation. Set `update_club_copy { links: { supportEmail } }` only after
the owner names or confirms it, or send them to `/admin?tab=contact`. Never assume their sign-in
email is the support address. If `support_email_set` is null, retry the readiness check; an
unknown value does not permit selling.

Name every open gate in your first reply, before you build, in the same message as the one bundled
question: a terminal that is not connected (send the owner to `/admin?tab=payments` now, so it is
done while you build), a missing support email (ask for the address in that same question), and a
club that is not open yet (`get_club_overview` returns `launch`; a club that has not launched
cannot publish a public Sales page). Drafting goes ahead meanwhile; do not discover these gates
through a refusal halfway through.

Publishing a page is not the same as the page taking buyers. `get_sales_page` returns `readiness`
with two parts. `publish` is what a publish needs: a valid, non-empty page document, a primary
offer that exists, is published and fits the page, and, when the page newly puts a paid offer on
sale, the club's support email. `activate` is what a buyer reaching it needs on top of that: the
page published, the club's CardCom terminal connected, a Funnel with a live version (a Thank You at
least), the course published and the club launched. Tell the owner which of these are still open.

## Step order

A funnel request runs these in order, in one turn: stage the offers, build the page and the Funnel
on the draft offers, then launch it all in one call when the owner asked for it live.

1. Readiness (above), named in the first reply.
2. The product: a course from `manage_course`, or a member tier from `manage_membership_tier`.
3. Offers and coupons: stage with `manage_offer` and `manage_coupon`. Do not apply them yet.
4. The Sales page: `create_sales_page`, author, `validate_sales_page_draft`, `edit_sales_page_draft`.
5. The Funnel: `preview_sales_funnel`, `edit_sales_funnel_draft` (a Thank You at least).
6. Launch: `apply_commerce_changes { changes, page_ids: [page_id] }` applies the staged offers and
   publishes the page and its saved Funnel in one transaction (see
   [references/offers-and-commerce.md](references/offers-and-commerce.md)). When nothing is staged,
   `publish_sales_funnel` publishes the saved Funnel and the page together (`publish_page`
   defaults to true); a separate `publish_sales_page` is not needed.
7. A/B tests (optional, only with two published versions).

A request that only changes a price or a coupon, with no page, is stage and apply in the same turn,
as before.

## Where the rest lives

Read the matching file before the step it names; each is one level down in this skill's `references/`.

| Case | File (read when ...) |
|---|---|
| Steps 2, 3 and 6: the product, `manage_offer` and `manage_coupon` values, the course page price, `apply_commerce_changes` and the one-call launch | [references/offers-and-commerce.md](references/offers-and-commerce.md) (read before staging any offer, tier or coupon) |
| Step 4: creating, authoring, publishing and rolling back a Sales page, including external pages | [references/sales-page.md](references/sales-page.md) (read before `create_sales_page`) |
| A designed HTML Sales page, and images for any page | [references/designed-page.md](references/designed-page.md) (read before `save_sales_funnel_page` or any image upload) |
| Step 5: the Funnel draft, checkout page, designed steps and Thank You, which offers the server accepts, publishing and rolling back | [references/funnel.md](references/funnel.md) (read before `edit_sales_funnel_draft`) |
| Step 7: A/B tests | [references/ab-tests.md](references/ab-tests.md) (read before `save_sales_funnel_experiment`) |
| Any tool refusal or error code | [references/refusals.md](references/refusals.md) (read when a call is refused) |

Calls, refused or not, are recorded in `get_audit_log` with `source: "mcp"`. The record is best
effort: a failed audit write is not retried, so an absent entry does not prove nothing happened.

## When you are done

Read back, do not trust the receipt alone: `get_sales_page` for the published version and
`readiness.activate`, `get_sales_funnel` for the live version. Tell the owner what is live, what
a buyer meets on each branch, and what still stands between the page and its first buyer, most
often the CardCom connection or the club's launch. When they want to look, send them to the live
page's `entry_url`, never to a copy on their machine. When the owner has not said whether it goes
live, the reply ends with the preview link and the one question from "What this skill forbids".

What happens after payment is not configured here. A buyer who had no account is signed in
automatically in the browser that paid, and still receives the access email. An existing member
signs in the usual way.
