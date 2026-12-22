# The three rings

## The three rings, in one paragraph each

**Ring A is words.** Club name, tagline, page headings, the mentor's text, copy fragments,
outbound links. `update_club_copy` writes them and the platform publishes them on write, with no
second step. That is how the platform is built, and it is not a reason to skip asking: if the
user has not told you what the new wording should be, get it from them before you write it. What
the ring being ungated means is that a wrong word is cheap to correct, not that nobody needs to
see it.

**A club with language experiences has words per language.** When `get_config` returns
`language_experiences` with `enabled: true`, members read their own language's page headings and
copy fragments, not the club's base copy. Send `language: "he"` or `language: "en"` with
`page_headings` or `copy_tokens`, and send one language per call. Without `language`, the tool
refuses and names the languages; that refusal is correct, because the base copy would change
where no member reads it. `language` goes only with those two fields: the name, tagline, mentor
text and links are one per club and go in a separate call without it. Email copy keys
(`memberInvite.*`, `purchaseWelcome.*`) carry their language in the key, so send them without
`language`. Read the current values in `language_experiences.languages.<he|en>` first.

**Ring B is design.** Colours, brand assets and the home page's block composition.
`preview_design_change` publishes them in the call itself and returns exactly what changed, from
what to what. Despite its name it is not a preview. A design draft somebody saved in the admin and
did not publish goes live with it and shows in the same diff; `get_config` shows whether one
exists. `publish_design` takes no argument and publishes only that admin draft, when the owner
asks. The home page's `home_blocks` is a whole-list replace: read the current list with
`get_config` and send all of it, because a block you leave out is removed. In a club with
language experiences enabled, each language has its own composition: send `language` with
`home_blocks`, and read that language's list in `language_experiences.languages.<he|en>.home_blocks`
instead of the top-level `home_blocks`. To undo, call
`preview_design_change` again with the old values, or revert a version in the admin versions tab
(`/admin?tab=brand-versions`).
See `brand-a-club`.

`set_member_languages` also requires `design_publish`. If a write returns `language_not_enabled`,
ask whether the owner wants English for members before turning it on. An explicit request to
enable English is enough. `enabled` switches language experiences on or off, and
`default_language` sets the default (`he` or `en`). The tool publishes the design draft in the same call. If `get_config` shows a pending draft, say it will go live too and get a yes first. If it returns `published: false`, explain `to_prepare` before trying again.
The owner admin stays Hebrew. Choosing USD (Carusela/carusela#11908) never turns on English.

**Ring C is money and access.** Prices, offers, trials, instalments, coupons and member tiers.
Only an owner or an admin of the club can call these tools. They stage, then apply, both in the
same turn when the owner asked for the change:

1. **Stage.** `manage_offer`, `manage_membership_tier` and `manage_coupon` each take the
   complete desired values, never a patch, plus a `request_id` you reuse on a retry. Staging
   changes nothing a member can see (except `manage_coupon`'s delete, archive and restore, which
   act at once: delete and archive once confirmed, restore without a confirmation): a new resource stays unpublished or inactive, and an
   existing live one is untouched until apply. To revise a staged draft, pass its `draft_id`
   with its exact `expected_revision`; `get_commerce_changes` lists your open drafts. If the owner
   decides against a staged change, `abandon_commerce_change` takes it back.
2. **Apply.** `apply_commerce_changes` takes the draft ids and revisions (and, optionally, Sales
   page ids and draft course ids to publish in the same batch) and applies them in that call. It
   returns what was applied and the buyer preview. The batch applies whole or not at all: a draft
   no longer staged at that revision, or a live row that changed since staging, refuses all of
   it. `preview_commerce_changes` writes nothing and only points at `apply_commerce_changes`;
   skip it. To undo, stage the previous values and apply them the same way.

What the server checks before it stages anything: an offer sells exactly one product (a member
tier or a course), its price is a whole number of agorot, its interval is `one_time`, `monthly`
or `yearly`, a one-time offer has no trial days, instalments are allowed only on a one-time offer
and then need 2 to 12. A percent coupon cannot exceed 100; a fixed one is in agorot. A member
tier here is the club's own membership level, not the platform package the club pays Carusela
for.

**The course page price is the owner's choice.** Of a course's one-time offers, one is shown on
its card, lock screen and course page (`isCoursePrimary`). An order bump always charges its own
offer's price, whatever the course page shows, so a course page showing a bump's cheaper price
is fixed by switching `isCoursePrimary` on the right offer, never by changing the bump and never
by asking Carusela: no approval is involved. `build-sales-funnel` has the steps.

**What stays human-only in Ring C: connecting the club's CardCom terminal.** A person does it by
hand in the admin payments tab, `/admin?tab=payments`, and the terminal credentials never pass
through MCP. `get_commerce_readiness` says where the club stands: `ready`, `not_connected`,
`not_synchronized` or `unknown`. Drafts can be prepared in every state; `can_publish_paid_offers`
requires both `status: "ready"` and `support_email_set: true`. Missing terminal readiness belongs
in the payments tab. A missing support email needs an address the owner names or confirms:
`update_club_copy { links: { supportEmail } }` or `/admin?tab=contact`. Never publish the sign-in
email as a support address without confirmation. An unknown support-email check gets a retry,
not permission to sell. Nothing in Ring C charges a member or refunds one (refunds have their own
tool, `refund_member_purchase`).

Sales pages and Funnels sit on top of Ring C. Each publishes in one call and rolls back in one
call, or a Sales page and its saved Funnel draft can go live inside the same commercial batch. See
`build-sales-funnel`.

**Feature flags are the owner's, in the admin.** Whether the community, groups, events, the AI
mentor or the agents page is on is switched in the admin under "יכולות הקהילה", `/admin?tab=features`.
MCP reads them through `get_config` and refuses to create content behind a flag that is off; it
does not flip one (setting a presenter photo with `set_presenter_photo` does turn cover generation on). The door
is that tab. If the owner cannot find the switch or wants a feature
that is not in it, offer to ask the team (see `asking-the-team.md`).
