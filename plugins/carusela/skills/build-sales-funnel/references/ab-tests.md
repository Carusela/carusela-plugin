# Step 6: A/B tests (optional)

### 6. A/B tests (optional)

Only once the Funnel has at least two published versions; before that
`get_sales_funnel_experiments` reports `state: "unavailable"`. The versions of a test may not differ
in checkout template, checkout content or bump `card`/`bullets` yet.

```
get_sales_funnel_experiments   { page_id }
save_sales_funnel_experiment   { page_id, experiment_id | null, expected_revision | null, name, variants }
start_sales_funnel_experiment  { page_id, experiment_id, expected_revision, expected_live_version,
                                 variants_digest }
end_sales_funnel_experiment    { page_id, experiment_id, expected_revision, expected_live_version,
                                 variants_digest, winner_version }
```

`variants` is 2 to 4 entries of `{ version, weight }`: distinct published versions, whole weights
of 1 to 99 that sum to exactly 100. Only a draft test can be edited. One test runs per Funnel at a
time; each new checkout session is pinned to one variant, and a session in progress keeps its
version. Saving returns the test's `revision` and `variants_digest`, and
`get_sales_funnel_experiments` returns the `live_version`: when the owner asked for the test to
run, pass those to `start_sales_funnel_experiment` in the same turn. Start and end each apply in
that call. A start on a test that is already running, or an end on one that already ended, is
refused and names the status.

Ending with a `winner_version` publishes that version as the new live Funnel; ending with null
keeps the live one. Pass a winner only when the owner named it.
