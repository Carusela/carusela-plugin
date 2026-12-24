# Steps 2, 3 and 6: the product, offers, coupons and the one-call launch

### 2. The product

A Sales page sells one product: a course or a membership.

- A course comes from `manage_course`. See `seed-club-content`.
- A membership is staged with `manage_membership_tier`: `name`, `description`, `rank` (its
  access rank) and `isActive`. It is the club's own membership, not the Carusela package
  the club pays for.

A page that sells a membership needs an offer for that membership.

### 3. Offers and coupons

Stage each with its own tool. Every call carries a new `request_id` (a UUID you reuse only to
retry the same request), and `values` holds the complete desired state, never a patch. Omit
`resource_id` to create; pass it to change an existing one. To revise a staged draft, pass its
`draft_id` together with its exact `expected_revision`; `get_commerce_changes` lists your drafts.

`manage_offer` values:

| field | rule |
|---|---|
| `name` | 2 to 120 characters |
| `description` | up to 2000, or null |
| `courseId` / `membershipTierId` | exactly one of the two |
| `priceAgorot` | whole agorot, 0 or more (₪490 is `49000`) |
| `interval` | `one_time`, `monthly` or `yearly` |
| `trialDays` | 0 or more, and 0 on a one-time offer |
| `allowsInstalments`, `maxInstalments` | one-time offers only; `maxInstalments` 2 to 12 and only with instalments on |
| `isPublished` | the state once applied, default true |
| `orderBumpOfferId` | the offer's own single order bump, or null |
| `isCoursePrimary` | a one-time course offer only: `true` makes it the price on the course's card, lock screen and course page; omit to keep the current value |

**Which price the course page shows.** A course can have several one-time offers: its own
price, a cheaper one used only as an order bump, a launch price. Exactly one of them is the
course page offer, shown on the course's card, lock screen and course page; every other offer
sells only where a Sales page, a Funnel step, an Order bump or a parent offer uses it, each at
its own price. `get_course_offers { course_id }` lists the course's offers, which one the course
page shows (`course_page_offer_id`) and where each one sells (`used_by`). When the course page
shows the wrong price (often a bump's cheaper offer), stage `manage_offer` for the offer that
should show, with its `resource_id`, its current values and `isCoursePrimary: true`, then
`apply_commerce_changes`: the slot leaves the other offer in the same write, and that offer needs
no change. Never fix it by changing the bump: an order bump always charges its own offer's price,
whichever offer the course page shows. This is the owner's choice and Carusela approves nothing.
The course page shows that offer's price only while it is published: `get_course_offers` says
`course_page: "held_unpublished"` when it is not. `isCoursePrimary` never goes in the same draft
that moves an offer to another course or interval: to move the current course page offer, stage
`isCoursePrimary: false` for it on its own and apply that first; to give a moved offer the slot,
apply the move first. Read the course back with `get_course_offers` after apply.

`manage_coupon` values: `code` (stored in upper case), `discountType` `percent` or `fixed`,
`discountValue` (a percent up to 100, or fixed agorot), `maxUses` or null, `validFrom` and
`validUntil` as ISO date-times with an offset (`validUntil` may be null), and `isActive`.

Staging changes nothing live: a new offer, membership or coupon stays unpublished or inactive, and an
existing live one is untouched until apply. The exception is `manage_coupon`'s delete, archive and
restore: they act at once with no apply, delete and archive after `confirm=true`, restore without it.

Then apply, in the same turn when the owner asked for the change:

```
apply_commerce_changes  { changes: [{id, revision}], page_ids?, course_ids? }
  -> what was applied, the buyer preview, readiness
```

Up to 50 drafts, 20 pages and 50 courses. It applies them in that call. The batch applies whole
or not at all: a draft that is no longer staged at that revision, or a live row that changed since
staging, refuses all of it and nothing is applied. It never charges anybody.

Tell the owner what went live: every price, interval, trial, instalment count, coupon and access
level, and the price-change effects the result lists for an existing offer (new buyers pay the new
price at once, active subscribers keep the plan and price they joined at, past orders do not
change).

To undo, stage the previous values with the same `manage_` tool and apply them the same way. A
staged change the owner decides against is taken back with `abandon_commerce_change`
(`draft_id`, `expected_revision`).

`page_ids` and `course_ids` make the same batch publish Sales pages and draft courses too. For a
selected page, apply publishes its current draft and, when the page's Funnel has a saved draft,
publishes that Funnel as well, all in one transaction. That is the shortest path for a new club:
stage the offers, build the page and the Funnel on draft offers, then apply the whole launch in
one call. A page in the batch still has to pass its own publish readiness, judged against the
proposed offers.

On a launched club, publishing a draft course tells its members (a bell notice, and an email for
the members it opens for), and the batch cannot publish one quietly. `apply_commerce_changes`
refuses such a course in `course_ids` before writing anything and names how many members would
hear. Ask the owner whether to announce it, publish the course first with
`set_content_visibility` (kind course) or `manage_course` and that `notify_members` answer, then
apply the batch. A course that is already published changes nothing there. Before Launch nobody is
notified, so the one-call path above stands.
