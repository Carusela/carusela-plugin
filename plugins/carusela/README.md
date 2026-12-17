# Carusela for Claude Code

Manage your Carusela club from Claude Code. Ask Claude to build a course, change the club's
branding, prepare a sales page or move your mailing lists from Rav Messer.

## Install

```
/plugin marketplace add Carusela/carusela-plugin
/plugin install carusela@carusela
```

Enter both commands inside Claude Code. The plugin connects to
`https://carusela.com/api/mcp`. Sign in through Carusela's browser OAuth flow with the account
that owns your club or has a team role there. Ask Claude to list your clubs and select the one
you want to work on.

## The skills

| skill | when it fires |
|---|---|
| `club-orientation` | before the first write. The tool map, the three rings, and what the MCP does not do, with the door to use instead |
| `onboard-to-carusela` | a new owner, or "where do I start / what next": reads the setup state, answers product questions from `search_carusela_help`, routes to the right skill |
| `migrate-from-rav-messer` | moving from legacy Rav Messer or Rav Messer V2, with optional Schooler content and access |
| `seed-club-content` | importing or bulk-creating courses, recordings, tutorials, guides and agents |
| `brand-a-club` | colours, logo, favicon, social card, published in the same call |
| `gate-club-access` | deciding what each access tier reaches |
| `build-sales-funnel` | offers, coupons, a Sales page (blocks, a designed HTML page, or the club's own site) and its Funnel, live in the call the owner asks for |
| `write-sales-pages` | drafting sales, upsell, downsell and thank-you pages with the club's offer, approved business details and Carusela page layouts |
| `write-emails` | writing a mailing or a series step: the copy, the layout that reads on a phone, and the checks before any test copy |
| `audit-club-content` | after an import or before a launch: what is invisible and why |
| `tune-club-mentor` | making the club's AI assistant answer from the club's own material |

They fire from their descriptions, so in practice you say what you want and the right one loads.
You can also name one: "use audit-club-content".

## What your account can do

Carusela checks your role in the selected club, and Claude can do what that role allows. Tool
inputs and results appear in your Claude conversation. Depending on the role, Claude can:

- read members' and leads' contact details and purchase status
- publish content, sales pages, funnels and design changes; publishing a post, a course or a
  recording can send members a bell notice and an email
- import mailing lists, schedule email campaigns, run email series and send member invitations
- request a refund for an existing purchase or subscription
- delete or archive content, coupons and other club records
- send a support request, or a help question Carusela's help could not answer, to the Carusela
  team

[Privacy](https://carusela.com/privacy) · [Terms](https://carusela.com/terms) · [MCP documentation](https://carusela.com/docs/mcp)
