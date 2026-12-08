# Categories and difficulty

## Categories: the trap

Only `courses`, `groups` and `ai_agents` have a real `category` field.

**Recordings, tutorials and guides join a category by carrying its exact name in `tags`.** So:

```
manage_category  scope: "recording"  name: "לייבים מלאים"
manage_library_item  kind: "recording"  tags: ["לייבים מלאים", "יום 1"]
```

The name in `tags` has to match the category name **character for character**. `"לייב מלא"`
against a `"לייבים מלאים"` category attaches to nothing, and nothing tells you. After creating
categories, check they are not empty — `audit-club-content` does this.

`scope: "recording"` is the shared pool for recordings, tutorials, guides and groups.
`scope: "course"` is the separate axis courses use. There is no third content pool.

**AI agents have their own category list**, a separate table: `scope: "agent"`. An agent's
`category` must name one of these exactly, and a fresh club has none, so `manage_library_item`
refuses every agent until you create one:

```
manage_category  scope: "agent"  action: "create"  name: "כלים"
manage_library_item  kind: "ai_agent"  action: "create"  title: "..."  category: "כלים"
```

A shared-pool category with the same name does not count: the agents page never reads it.
`scope: "agent"` also supports `list`, `rename` (it moves every agent carrying the old name),
`delete` (confirm first, like the other scopes) and `reorder` with every agent category id in the
new order. `reorder` works for this scope only.

## `difficulty` is a closed set

Exactly four values, on recordings, tutorials and guides:

```
מתחילים · ביניים · מתקדמים · כל הרמות
```

Anything else fails with a raw Postgres constraint name. `"בינוני"` and `"מתקדם"` are both
wrong and both look right.
