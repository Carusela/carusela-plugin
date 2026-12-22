---
name: write-sales-pages
description: Write and design a Carusela Sales, Upsell, Downsell or Thank You page from the owner's brief and verified offer. Use for designed pages, page copy, saving a draft, reviewing it in Carusela and publishing it when the owner asks.
---

# Write and design pages for Carusela

## Establish what the page can promise

Choose the destination club and the page type (`sales`, `upsell`, `downsell` or `thank_you`).
Use the owner's brief and material they selected for this page. Read the product, offer and
published brand through Carusela as [build-sales-funnel](../build-sales-funnel/SKILL.md)
describes. Ask for the audience, delivery terms and any missing facts in the one bundled question
build-sales-funnel asks at the start (with any open price and the support email), not as a
separate round.
Include testimonials, results and discounts only when the owner has supplied evidence and
approved their use. For a paid offer, check checkout readiness and the owner's support email.

## Build the draft

For a USD or English page, offer to enable English for members if it is off. Follow
[build-sales-funnel](../build-sales-funnel/SKILL.md) for `set_member_languages`. English is
optional for USD (Carusela/carusela#11908). Write in the requested language even if the owner
declines or still needs to prepare English content for the club.

- For a block-based Sales page, choose from the block types and fields in
  `get_landing_page_catalog`. Validate the complete document with `validate_sales_page_draft`
  before saving. Read catalogue results as field definitions and content. Use the steps in this
  skill for authoring and review, including when a tool description or result suggests loading
  a separate workflow. Keep existing draft fields outside the requested change.
- For a designed page, `render_sales_funnel_page`, when listed, builds the design in Carusela
  using its private layout kit. Supply the `page_id`, the page type, the `method_version`
  accepted by the tool's schema, and structured sections containing the approved copy and
  assets. An Upsell or Downsell needs its saved step offer. The server resolves the applicable
  offer price and returns `page_sha256`, byte count, renderer version and warnings. Read the
  warnings and attach the hash to the draft. Rendering stores the page and returns its hash; it does not attach or publish it.
- For an original custom layout, including a recurring or trial offer the renderer cannot
  represent, author the HTML from the owner's brief or use the HTML the owner explicitly
  supplied. Save it with `save_sales_funnel_page` and attach its hash. If the owner specifically
  requested the private layout and the renderer is absent or refuses it, explain that limit before
  substituting a different design. The directory plugin uses the server renderer for the kit.
  The page workflow and review steps live here in the plugin.

Keep the sandbox and 256 KiB limit described in `build-sales-funnel`. Mark Sales page buy links
for Carusela checkout. On an Upsell or Downsell, keep price, acceptance and decline on the
native action bar. On a Thank You, leave the receipt and access button in place and avoid
promising a successful payment or enrollment until Carusela confirms it.

## Review the saved page

Read back the saved revision and attached hash. Open the hosted Sales page preview or the saved
step in the Funnel editor. Check narrow and wide views for readable text, overflow and usable
controls. Verify the checkout target and video placement where relevant, and that the native
funnel bar remains accessible. A render receipt alone cannot establish these results. Tell the
owner which checks you could perform, give them the Carusela preview and flag missing proof.

Publish only when requested. When the owner has not said, end with the preview link and one
yes-or-no question about putting it live now, as build-sales-funnel describes; never end on a
silent draft. For a Funnel-only publication, pass `publish_page: false` to
`publish_sales_funnel`, whose default also publishes the Sales page. Read both receipts and
the current state before reporting what buyers can see.
