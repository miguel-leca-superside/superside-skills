# Contributing a skill

The Superside Skills Directory is where skills authored in Claude become
shareable across the whole org. This is the missing piece that Claude itself
doesn't provide: custom Skills on claude.ai are **per-user** and **can't be
centrally managed** — this directory is the org-wide layer on top.

You don't need to be technical to contribute. If you've built a skill in
Claude, you can submit it.

---

## What a skill is

A skill is a **folder** with a `SKILL.md` file — the open
[Agent Skills](https://agentskills.io) format that Claude exports. It may also
bundle `references/`, `scripts/`, or `assets/`.

```
my-skill/
├── SKILL.md          # required: name + description + instructions
├── references/       # optional
├── scripts/          # optional
└── assets/           # optional
```

This is exactly what you get when you export a skill from Claude — so there's
nothing to reformat.

### Exporting from Claude

- **claude.ai** → Settings → Features → your custom Skill → download the `.zip`.
- **Claude Code** → your skill is a folder at `~/.claude/skills/<name>/`
  (personal) or `.claude/skills/<name>/` (project). Zip that folder.

### Naming rules (checked on upload)

- `name` in the frontmatter must match the folder name
- lowercase letters, numbers, and hyphens only; ≤ 64 characters
- no consecutive hyphens; can't start or end with a hyphen
- **can't contain the words `claude` or `anthropic`**, and no XML tags
- `description` must say what it does *and* when to use it (≤ 1024 chars)

---

## How submission works

```
 1. AUTHOR            2. UPLOAD                 3. REVIEW               4. PUBLISH
 ┌──────────┐  zip/   ┌───────────────────┐ PR ┌────────────────┐ merge ┌─────────┐
 │  Claude  │ folder  │ web app validates │───▶│ admin sorts it │──────▶│ live in │
 │  export  │───────▶ │ → submissions/... │    │ into skills/.. │       │ gallery │
 └──────────┘         └───────────────────┘    └────────────────┘       └─────────┘
```

1. **Author** your skill in Claude and export it.
2. **Upload** it on the "Import a Skill" page — drag in the `.zip` or the
   folder. The app validates the naming rules, records you as the author (from
   SSO), and asks for your **team** and **visibility**. Behind the scenes it
   writes your skill, untouched, into [`/submissions`](./submissions) on a
   branch and opens a pull request.
3. **Review** — an admin reads the skill, assigns a section + subcategory,
   adds tags, and moves it into the catalog.
4. **Publish** — merging the PR makes the skill appear in the gallery.

You can also skip the web app and open a PR yourself: drop your skill folder in
`/submissions/<name>/` with a `meta.json` (see below) and open a pull request.

---

## The `meta.json` sidecar

Your `SKILL.md` is never edited — we keep it pristine so it round-trips back
into Claude cleanly. Everything the directory needs that the export can't carry
lives in a small `meta.json` **next to** the `SKILL.md`.

At submission time it's partial:

```json
{
  "author": "you@superside.com",
  "authorName": "Your Name",
  "team": "Marketing",
  "visibility": "internal",
  "source": "claude.ai",
  "status": "pending",
  "submittedAt": "2026-07-27"
}
```

At promotion the admin adds `tags`, flips `status` to `approved`, and stamps
`approvedAt`. The skill's **section and subcategory come from where the folder
lives** (`skills/<section>/<subcategory>/<name>/`) — they're never written into
`meta.json`. The full contract is in
[`templates/meta.schema.json`](./templates/meta.schema.json), and there's a
copy-paste starting point in [`templates/skill/`](./templates/skill).

`visibility` values: `internal` (whole org) · `team-only` (owning team) ·
`public` (external / shareable).

---

## For admins: promoting a submission

1. Review the skill in the PR. Audit any bundled `scripts/` before approving.
2. Pick the section + subcategory and move the whole folder:

   ```bash
   git mv submissions/<name> skills/<section>/<subcategory>/<name>
   ```

3. Edit `meta.json`: add `tags`, set `"status": "approved"`, add `"approvedAt"`.
4. Merge. The gallery rebuilds and the skill goes live.

### Adding a section or subcategory

Sections and subcategories are just folders under `skills/`. Add a new one by
creating the folder and adding it to the sidebar config in the app. Keep folder
names lowercase-with-hyphens to match the skill naming convention.
