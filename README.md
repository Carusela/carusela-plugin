[![Carusela for Claude Code: Your club. One conversation.](assets/brand/social-preview.png)](https://carusela.com)

# Carusela for Claude Code

[![License: MIT](https://img.shields.io/badge/License-MIT-163300?style=flat-square&labelColor=0e2200)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-9fe870?style=flat-square&labelColor=163300)](#install)
[![Visit Carusela](https://img.shields.io/badge/carusela.com-Visit-9fe870?style=flat-square&labelColor=163300)](https://carusela.com)

[Install](#install) · [Skills](#the-skills) · [Permissions and data](#what-your-account-can-do) · [Contributing](#contributing)

Run your [Carusela](https://carusela.com) club from Claude Code. Build courses, upload a library,
brand the club, set access tiers, build sales pages and funnels and configure its AI mentor, by
talking to Claude.

## Install

```
/plugin marketplace add Carusela/carusela-plugin
/plugin install carusela@carusela
```

Enter both commands inside Claude Code. The plugin connects to
`https://carusela.com/api/mcp`. On first use, sign in through Carusela's browser OAuth flow with
the account that owns your club or has a team role there. If you have several clubs, select the
one you want Claude to work on.

## The skills

The ten skills guide those workflows.

| skill | what it is for |
|---|---|
| `club-orientation` | the map, and which refusals are correct so Claude stops trying to route around them |
| `onboard-to-carusela` | a personal onboarding assistant: reads where your club stands, answers how-to questions from Carusela's own help, and takes you to the next step |
| `migrate-from-rav-messer` | planning, staging and verifying a move from Rav Messer, with optional Schooler content and access |
| `seed-club-content` | importing or bulk-creating content without losing fields or publishing early |
| `brand-a-club` | colours, logo, favicon and social card, published in the call you ask for them |
| `gate-club-access` | what each access tier reaches |
| `build-sales-funnel` | offers, coupons, a sales page (blocks, your own designed HTML page, or your own site) and its funnel, live when you ask for them and one request away from the previous version |
| `write-sales-pages` | drafting sales, upsell, downsell and thank-you pages with the club's offer, approved business details and Carusela page layouts |
| `audit-club-content` | what got created successfully and is still invisible |
| `tune-club-mentor` | making the club's AI assistant answer from your own material |

They load from their descriptions, so in practice you say what you want. You can also name one:
"use audit-club-content".

## What your account can do

Carusela checks your role in the selected club. A call can return private club content and
personal data to Claude. For example, member lookups can return contact details and a purchase
lookup can return a member's name and payment status. Tool inputs and results can appear in your
Claude conversation. People with audit access can review club activity with `get_audit_log`.

- **Changes members see immediately.** `update_club_copy` publishes wording and mentor settings.
  `preview_design_change` publishes the design in the same call. Changing access or content
  visibility can affect existing members immediately.
- **Drafts and publication.** Sales pages and funnels have draft and publish tools. Publishing a
  funnel also publishes its page by default. Offers, tiers and coupon changes can be staged and
  applied together. Deleting or archiving a coupon takes effect when confirmed. A funnel A/B test
  can start in one call, and ending it with a winner publishes that version immediately.
- **Email and imports.** Before sending a campaign or member invitations, Claude shows the
  recipient count for your approval. Publishing a recording asks whether to notify members, and
  notifying sends them a bell notice and an email. For a Rav Messer mailing list, choose the source export and
  the destination club. You can upload the CSV through the club admin. Claude can then show the
  staged counts, rejection reasons and list changes. Activating that upload requires your approval.
  Activation can change who qualifies for a scheduled campaign.
- **Payments.** An authorized account can request a refund for an existing purchase or subscription
  charge. Carusela records the request and sends it to the club's CardCom terminal for processing.
  A pending request still needs confirmation from CardCom. Members make purchases at checkout.
- **Images.** Carusela can generate a cover for a course or other supported content and attach it to
  that item. Cover generation can use the club's credits.
- **The club's address.** The owner can move the club to a new address on the platform
  (`<label>.carusela.com`). The first call only shows the warning; the move happens on a second,
  confirmed call, and the old address keeps redirecting. A custom domain is not changed here.
- **Leads.** People with member data access can read a funnel's leads, including email, name and
  phone.

For a migration involving another source connection, choose the source account and what to copy
to the selected club. Files you choose to import go to Carusela, including any personal data
in the selected export. You can use an export from either version of Rav Messer.

[Privacy](https://carusela.com/privacy) · [Terms](https://carusela.com/terms) · [MCP documentation](https://carusela.com/docs/mcp)

## Requirements

- [Claude Code](https://claude.com/claude-code)
- A Carusela account that owns a club or has a team role in one

## Contributing

Found a missing workflow or an unclear instruction? [Open an issue](https://github.com/Carusela/carusela-plugin/issues)
with what you asked Claude to do and what you expected. Leave out tokens, member data and
private club content.

Skill improvements and documentation fixes are welcome as pull requests. Each skill lives in
[`plugins/carusela/skills`](plugins/carusela/skills). Check tool names, permissions and approval steps against the current server.

For articles, demos and integrations, the [brand assets](assets/brand) include the logo,
wordmark, banner source and a social preview image.

## Licence

MIT. See [LICENSE](LICENSE).
