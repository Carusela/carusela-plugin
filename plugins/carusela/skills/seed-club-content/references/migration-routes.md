# Moving a club from another platform: member, bundle, erased-person and newsletter routes

- **Content only** (courses, lessons, video links): the tools in this skill. Keep every source id
  out of member-visible fields, as in `SKILL.md`, and report the id mapping.
- **Members and their access too**: read `club-migration://contract` before any write. It is the
  flow built for a whole-club move: a session, a validated manifest, a plan the owner approves once,
  resumable batches. It asks for record hashes and file digests, so it needs a session that can run
  code (Claude Code with a shell). If you cannot compute what it asks for, say so to the owner
  rather than recreating members by hand, and offer to send it to the Carusela team with
  `submit_support_request` (see `../club-orientation/references/asking-the-team.md`) so they can help move it.
  A member export file needs no shell: see the next bullet.
- **A member export file** (CSV or Excel from Schooler, Rav Messer, Teachable or a spreadsheet)
  goes through the owner's upload in the club's admin, never row by row into `import_members` or
  `stage_migration_records`. With this upload the file's rows go from the owner's browser to the
  club without passing through the conversation (the staged-records, mailing-contact and Rav
  Messer mail routes do pass rows and contact details through it), and the server hashes the manifest, so no shell is needed.
  1. `create_migration_session`.
  2. `get_migration_member_upload` with the `session_id`, then send the owner to its `upload_page`,
     where they pick the file, map its columns with a preview and save.
  3. Call it again once the owner says the file is saved. While rows are missing it says what to
     do; when every row is staged it answers a ready, hashed `manifest`.
  4. `validate_migration_manifest` with that `manifest` and `use_staged_records: true`, no `records`.
  5. `plan_migration_import`, then the owner approves the plan in the admin.

  A session holds one inventory, and saving a file replaces anything staged in it. Courses and
  lessons go in a separate session, which can start only after this one is finalized or cancelled:
  a club has one open session, and `create_migration_session` answering `created: false` returned
  that open one, so check what it holds first. Leave `source_namespace` at its per-session default
  (each member is then matched by email) unless the file's ids come from a named source account
  that a later import should match by. A member file records no mailing consent: mailing contacts
  go through `get_mailing_upload`, as below. If `tools/list` has no `get_migration_member_upload`,
  the club's server predates it: use the bullets around this one.
  `club-migration://contract` (`member_file`) has the same steps.
- **A large account** (people, memberships, fields and messages each count as a record) does not
  fit `validate_migration_manifest`'s one-request byte limit. Stage the records first with
  `stage_migration_records`: chunks of up to 5,000, each at its offset from 0, with the bundle's
  total as `record_count` on every chunk, until the answer says `complete: true`. Then call
  `validate_migration_manifest` with `use_staged_records: true` and no `records`. A chunk whose
  answer was lost is sent again exactly as it was; a position is written once, so that changes
  nothing. `restart: true` is the only way to replace what was staged. `get_staged_migration_records`
  and `get_migration_validation_items` page what the server holds and what validation reported.
  A bundle holds at most 50,000 records. For a larger account, do not split it yourself: stop and
  offer to send it to the Carusela team with `submit_support_request` (`kind: "feature_request"`,
  with the record counts), who will help them move it. Without that tool, the owner files it at
  `/admin/support` or writes to support@carusela.com.
  `club-migration://contract` (`large_bundles`) has the same steps.
- **A record refused with `migration_record_erased`** means the club erased someone on request while
  this session is open. `validate_migration_manifest` and `stage_migration_records` name the
  `source_uid` of the member record, or of a record that points at it. Remove that record, the
  records that point at it, every other member record with the same address, and what points at
  those, then validate again. A bundle already staged restarts with `restart: true`. Removing only
  the record named can leave another record of that address that imports and gets mailed. Never
  change the address, the phone or the source id to get past it. A record can be refused for a
  phone it shares with the person erased, so someone else may be in what you remove: tell the owner
  they can add that person by hand after the import. `club-migration://contract` (`erased_people`)
  has the same steps.
- **A newsletter list inside the export** stays on that manifest path: the owner's approval of the
  plan is its activation. Its lists and tags, and each person's place on them, are the exception:
  the import stages them, and they come into the club only after the owner's own yes once the
  import is finished. Call `get_staged_mailing_lists` with the `session_id`, tell the owner its
  counts (lists, tags, active and left memberships), and only after an explicit yes call
  `activate_staged_mailing_lists` with that read's `digest`, again with the same digest until
  `memberships_remaining` is 0. Activating sends nothing by itself and gives nobody consent, and a
  series that starts from a tag or a connected list does not start for the people it brings in. But
  when it adds people to a list or tag the club already has, an active event series or date series
  on it, or a campaign already scheduled to it, mails those who may be mailed, with no new
  recipient count: tell the owner that before they say yes. What is never activated is deleted
  about 30 days after the import, or when the session is cancelled.
- **A mailing list that arrives on its own** (a Rav Messer export of contacts, lists and tags)
  goes through the owner's file upload, `get_mailing_upload` and its
  `upload_page`, never row by row through the conversation; a short list of a few hundred can use
  `import_mailing_contacts`, or `stage_mailing_contacts` in a club that already sends. See
  `../club-orientation/references/newsletter-list.md`.
