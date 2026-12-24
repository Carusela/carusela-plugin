# Step 4: the Sales page

### 4. The Sales page

```
create_sales_page  { request_id, product_kind, product_id, offer_id, title, slug,
                     entry_mode?, external_url?, seed_fields?, lesson_ids? }
```

- `product_kind` is `course` or `membership_tier`, and `offer_id` is an existing offer for that
  product. Draft offers and draft products are fine at this stage; they block publication, not
  authoring.
- The primary offer must cost more than 0: a Sales page does not sell a free offer
  (`free_primary_offer_not_supported`). For free sign-ups, build a lead funnel instead.
- Leave `language` out. It applies only when `get_config` returns
  `language_experiences.enabled: true`; on any other club the call is refused ("language was sent,
  but language experiences are not enabled").
- `slug`: lowercase letters and digits in hyphen-separated groups, up to 100 characters. It
  cannot change once the page has been published.
- `title`: 2 to 160 characters.
- `entry_mode` is `hosted` (the default: Carusela serves the page) or `external`.
- **An external page is the club's own site.** Pass `external_url`: a public `https` address
  with no query, fragment, port or credentials. The content stays on that site, and its buy
  button links to the Carusela checkout on the club's own address. An external page takes no
  `seed_fields` and no `lesson_ids`.
- `seed_fields` (`title`, `cover`, `description`, `instructor`) and `lesson_ids` (up to 100,
  published lessons of that course only) copy course material into the first draft. A member
  membership page cannot seed from a course.

It never publishes. It returns the page id, `readiness`, `first_remediation` and the admin link.
Repeating the identical request with the same `request_id` returns the same draft.

Then author it:

```
get_sales_page             -> draft_document (the exact shape the edit takes back),
                              draft_revision, product, primary_offer, brand_kit,
                              authoring_context, versions, readiness
validate_sales_page_draft  -> the first thing wrong, by path; writes nothing
edit_sales_page_draft      { page_id, expected_draft_revision, document }
select_sales_page_primary_offer { page_id, offer_id }
```

The document is `{ schemaVersion: 1, slug, title, seo: { title, description, ogImageUrl },
blocks }`, with up to 100 blocks. Every block carries an `id` that is a UUID, unique in the page:
keep the ids `get_sales_page` returned, and give a new block a fresh random UUID v4, never a name
such as `hero`. `seo` always carries all three keys, with `null` for an empty one
(`ogImageUrl: null`, never left out). Validate before saving. Re-read after every save, because
the draft revision moves. Do not copy any `brand_kit` value into a block.

To switch an existing page between hosted and external, or change its external address:

```
set_sales_page_entry  { page_id, expected_draft_revision, entry_mode, external_url? }
```

It saves into the draft (a hosted page takes no `external_url`), so the switch reaches buyers only
through the publish below. Once an external page is published:

```
get_sales_page_external_integration  { page_id }
  -> checkout_url, published_external_url, connection
```

Check that `published_external_url` matches the external page the owner selected and that
`checkout_url` is an HTTPS checkout on the selected club's public host, at
`/checkout/sales/<entry-id>`. Give the website owner this checkout address to use as the
destination of their existing buy link, in the same window. The destination can carry the
campaign's utm_source, utm_medium, utm_campaign, utm_content, utm_term and fbclid.
Carusela does not need access to their website repository or deployment account.
To test the connection, the owner starts the link test on the Sales page's admin screen
and clicks the external buy link in the same browser. Read `connection` for the result.

Publishing:

```
publish_sales_page   { page_id }           -> published, version
rollback_sales_page  { page_id, version }  -> rolled_back, restored_from_version, version
```

`publish_sales_page` publishes the saved draft as a new version, in that call. It refuses while
the page is not ready and names what is missing, and a club that has not launched yet cannot
publish a public Sales page. When the saved draft is already the live version it answers
`already_live` and appends nothing, so a repeat is safe.

When the owner asks to see the page before it goes live, `preview_sales_page { page_id }` returns
the exact `candidate_document`, the `entry_url` and the `admin_url`, and writes nothing.
`preview_sales_page_rollback { page_id, version }` does the same for an older version.

To undo a publish, `rollback_sales_page` with a `version` from `get_sales_page`'s history restores
it in one request. A rollback appends the old document as a new version and edits nothing, so a
rollback can itself be rolled back. It has no repeat guard: a second identical call appends the
same version again, so call it once.
