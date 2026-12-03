# Carusela for Claude Code

Run your club from Claude Code. This plugin connects the Carusela MCP and adds ten skills that
keep an agent inside what the surface actually allows, so it stops guessing at fields that are
refused on purpose and stops publishing things nobody asked for.

## Install

```
/plugin marketplace add Carusela/carusela-plugin
/plugin install carusela@carusela
```

The MCP server comes with it. On the first Carusela tool call Claude Code opens the OAuth flow
against `https://carusela.com/api/mcp`; approve it with the platform account that owns the club.
Nothing else to configure, and no token to paste anywhere.

If your account reaches more than one club, every tool needs a `club_id`. Ask Claude to
"list my clubs" once and it will carry the right one from then on.

## The skills

| skill | when it fires |
|---|---|
| `club-orientation` | before the first write. The tool map, the three rings, and what MCP will never do |
| `onboard-to-carusela` | a new owner, or "where do I start / what next": reads the setup state, answers product questions from `search_carusela_help`, routes to the right skill |
| `migrate-from-rav-messer` | moving from legacy Rav Messer or Rav Messer V2, with optional Schooler content and access |
| `seed-club-content` | importing or bulk-creating courses, recordings, tutorials, guides and agents |
| `brand-a-club` | colours, logo, favicon, social card, published in the same call |
| `gate-club-access` | deciding what each access tier reaches |
| `build-sales-funnel` | offers, coupons, a Sales page (blocks, a designed HTML page, or the club's own site) and its Funnel, live in the call the owner asks for |
| `write-sales-pages` | writing and designing Sales, Upsell, Downsell and Thank You pages with the private guidance served through Carusela MCP |
| `audit-club-content` | after an import or before a launch: what is invisible and why |
| `tune-club-mentor` | making the club's AI assistant answer from the club's own material |

They fire from their descriptions, so in practice you say what you want and the right one loads.
You can also name one: "use audit-club-content".

## What this cannot do, by design

Prices, offers, coupons, trials and access tiers decide money and access. A tool stages the
change and `apply_commerce_changes` applies it, both in the same turn when the owner asked for it:
the owner's request is the approval. There is no confirmation token and no second call, for these
or for Sales pages, Funnels and A/B tests. Nothing charges a member, and the payment terminal is
connected by hand in the admin. Two writes still wait for the owner: an email to real people needs
their yes to the recipient count, and a migration import needs its plan approved in the admin.

Feature flags are switched by the owner in the admin under "יכולות הקהילה". The navigation
rail is edited in the admin as well. The home page's block list is a design change, published
in the same call like colours.

There are no repository, deploy, DNS or domain tools here, and the platform stores no
corresponding credentials. Claude Code may already hold your own GitHub and Vercel sessions
locally; those never enter Carusela MCP.

## Things about this surface worth knowing

Not bugs, and the skills handle all of them for you. Listed because each one is a place where the
obvious guess is wrong:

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
  moment they are created; a recording and a tutorial start as drafts. All four accept
  `is_published` on create, so staging a batch nobody has reviewed means passing it explicitly.

## Private page guidance

`write-sales-pages` fetches licensed instructions from Carusela for an eligible club. The
customer's Claude Code uses their local business context to write the page. The private method is
not bundled in this public plugin. Responses still reach the customer's client and can remain in
session history; access control does not make them impossible to copy. Drafts and previews stay
in Carusela, and publication follows the owner's request.

## Safety

Every call is written to the club's audit log with `source: "mcp"`, including failures and their
arguments, with emails redacted. Ask Claude to "show the audit log" to see what any session did.

Design, commerce, Sales page and Funnel changes apply in the call that makes them:
`preview_design_change` publishes despite its name and returns each field's old and new value. A
tool that still receives `confirmation_token` refuses the call and names the retired argument. To
undo, `rollback_sales_page` and `rollback_sales_funnel` restore an earlier version in one request;
a design goes back by applying the previous values again or by reverting a version in the admin
versions tab, and a commercial change by staging and applying the previous values.

Member names, emails and phone numbers come back only from the member tools, such as
`list_members` and `get_member`, which only the club's owner and admins can use. `get_member_stats`
gives counts only.
