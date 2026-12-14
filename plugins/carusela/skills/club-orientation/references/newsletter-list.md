# Bringing in a newsletter list

## Bringing in a newsletter list

### A file, or more than about 500 rows

`import_mailing_contacts` and `stage_mailing_contacts` take at most 500 contacts per call and
carry every row through the conversation. For the owner's export (Rav Messer or another mailing
system), a list with lists and tags, or anything over about 500 rows, use the owner's file upload
instead. With the admin upload the rows go from the owner's browser to their club, and Claude
can read the preview counts.

1. **Send the owner to the page.** `get_mailing_upload` returns `upload_page`, the audiences tab
   of the club's own admin. The owner picks the file there (CSV only, up to 100,000 rows), maps
   its columns and confirms that the active people agreed at the source. The consent date always
   comes from a column, per row. The consent version and source come from a column, or the owner
   types one value for the whole file, and each consent records that (`declared_for_file`). A row
   marked as removed only records that the person left the lists named in its own cells, gets no
   consent and removes nobody already on the club's lists; a removed row with no list is rejected
   (`left_without_list`).
2. **Read the progress.** Call `get_mailing_upload` again; with no id it reads the owner's latest
   upload. While `complete` is false, rows are missing: the owner picks the same file again with
   the same columns and values, and rows already received are not taken twice. An upload not
   finished within seven days is closed.
3. **Show the preview.** Tell the owner `valid_rows`, how many get consent (`active_rows`) and how
   many are recorded as having left (`left_rows`), `rejected_rows` by `rejected_by_reason`, and
   each list and tag with whether the club has it already (`in_club`). Page them with
   `lists_offset` and `rejections_offset`, 50 at a time, or point the owner to the same screen on
   the upload page. Say that an address the club holds an unsubscribe, a suppression or a decision
   for gets no new consent, that a list the club has is used as it is, what
   `package_member_count.note` says about the package's member ceiling, and that nothing is sent.
4. **Activate only after an explicit yes.** Call `activate_mailing_upload` with the `upload_id`
   and the `digest` from that read, never one you computed. While `done` is false, call again with
   `activation.digest`, without asking the owner again. If the digest no longer matches while the
   upload is still staging, read again, show the new counts and ask again. Activation sends
   nothing by itself, but everyone it grants consent to is then reached, with no new recipient
   count, by a campaign already scheduled to their lists and by the club's active series. Tell the
   owner that before they say yes.
5. **Report** the activation counts from the reviewed upload's receipt. `cancel_mailing_upload` drops an upload that was not
   activated, only when the owner asks.

### A short list

`import_mailing_contacts` makes every address mailable at once: it joins the `all` audience in
the same call. In a club that already sends campaigns or runs a series (`get_email_campaigns`,
`get_email_series`), a campaign scheduled earlier could reach those addresses before the owner
agreed. There, use `stage_mailing_contacts` instead. A Rav Messer or other platform migration
with a manifest is neither: its contacts go through the migration plan, whose approval is their
activation. Its lists and tags, and who is on each, wait for the owner's separate yes after the
import (see `../../seed-club-content/references/migration-routes.md`).

Staging lives in the owner's open migration session (`create_migration_session`, then the same
`session_id` on every call), and activation is refused until the owner has approved that
session's plan in the admin; the refusal names `plan_migration_import` and
`/admin/migrations/<id>/plan`. That is the door, not a bug.

1. **Stage.** `stage_mailing_contacts` takes up to 500 contacts per call, each with its consent
   evidence (`consented_at`, `consent_version`, `source`), and the owner's own `attestation`.
   Send the rest in more calls. A staged address counts nowhere and reaches no provider.
2. **Read and show.** `get_staged_mailing_contacts` returns `staged_total` and the count per
   list. Tell the owner those numbers, and that addresses the club has unsubscribed, suppressed
   or already holds a decision for are skipped. The rest count in the `all` audience at once, so
   a scheduled campaign that has not started sending includes them.
3. **Activate only after an explicit yes.** Call `activate_staged_mailing_contacts` with the
   `staged_digest` from that read, never one you computed. One call activates at most 500: while
   `done` is false, call again with the same digest, without asking the owner again. If the read
   shows `activation_in_progress`, continue with that digest, not `staged_digest`, also without
   asking.
4. **Report.** When `done` is true, tell the owner the totals, including `not_activated`.

If activation says the staging changed, something was staged after the read: read again, show
the owner the new counts and ask again. Staging is discarded if it is never activated: on a
cancel, when the session's connected import expires, or after about 30 days untouched;
`discarded_after` in the read gives the date. These tools return counts, never addresses. Do not
print the addresses back or ask for them back.
