# Skills catalog

This is the **approved** catalog — the source of truth for every skill in the
Superside Skills Directory. The gallery app reads this tree to build the grid.

## How it's organized

```
skills/
  <section>/            a top-level group shown in the sidebar
    <subcategory>/      a bucket within that section
      <skill-name>/     one skill · folder name == the SKILL.md `name`
        SKILL.md        pristine — exactly as exported from Claude
        meta.json       the directory's taxonomy sidecar (see /templates)
        references/     optional bundled docs (as exported)
        scripts/        optional bundled code (as exported)
```

`section` and `subcategory` are read from the **folder path** — they are the
single source of truth for a skill's place in the tree. Everything the Claude
export can't carry (team, tags, author, visibility, status) lives in
`meta.json` beside the `SKILL.md`.

## Current sections

| Section          | Subcategories                                                             |
| ---------------- | ------------------------------------------------------------------------- |
| `creative-skills`| operational · strategy · concepting-and-exploration · production · delivery-and-quality |
| `pm`             | scoping · account                                                         |
| `marketing`      | branding · presentation                                                   |
| `tpd`            | brand-brain · brand-models · superads                                     |

## The rule that keeps skills portable

**Never edit a skill's insides to categorize it.** Categorizing a skill means
(a) *where its folder sits* in this tree and (b) *what's in its `meta.json`* —
never a change to `SKILL.md`. That's what lets a skill round-trip cleanly:
export from Claude → live here → download → drop straight back into Claude.

New skills don't land here directly — they arrive in `/submissions` and an
admin promotes them. See [CONTRIBUTING.md](../CONTRIBUTING.md) for the flow.
