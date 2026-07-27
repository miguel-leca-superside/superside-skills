# Superside company skills

The **source of truth** for Superside's internal AI-agent skills. Every approved
skill the team uses lives here, authored in the open [Agent Skills](https://agentskills.io)
format (a folder with a `SKILL.md`).

This repo is consumed two ways:

- **The Skills Directory web app** browses this catalog (people discover and submit skills).
- **The `skills` CLI** installs skills from here straight into an agent.

> This is a content registry, not an application. The web app lives in a separate
> repo and reads from this one.

## Install a skill with the CLI

```bash
# Browse everything in the registry
npx skills add miguel-leca-superside/superside-skills --list --full-depth

# Install a specific skill into your agent (Claude Code, Cursor, …)
npx skills add miguel-leca-superside/superside-skills --skill brand-compliance-check --full-depth
```

> **Why `--full-depth`?** Skills here are nested two levels deep
> (`skills/<section>/<subcategory>/<name>/`), and the stock CLI only walks one
> level by default. The Superside fork of the CLI sets full depth automatically,
> so once you use that you can drop the flag.

## How it's organized

```
skills/                            approved catalog · what the app + CLI read
  <section>/                       creative-skills · pm · marketing · tpd
    <subcategory>/                 operational · strategy · scoping · …
      <skill-name>/                folder name == the SKILL.md `name`
        SKILL.md                   PRISTINE — exactly as exported from Claude
        meta.json                  our sidecar (author, team, tags, status…)
        references/ scripts/ …     optional bundled resources

submissions/                       pending uploads, uncategorized · not installable
templates/                         SKILL.md + meta.json starting points + schema
```

Two rules keep skills portable:

1. **`section` / `subcategory` come from the folder path** — never duplicated in
   `meta.json`. Moving a skill's folder is how it gets categorized.
2. **`SKILL.md` stays pristine** — exactly what Claude exports. Our metadata lives
   in the sibling `meta.json`, so a skill round-trips cleanly back into Claude.

## Contributing

New skills arrive from people exporting them from Claude and submitting them.
They land in `submissions/`, get reviewed, and an admin promotes them into
`skills/<section>/<subcategory>/`. See **[CONTRIBUTING.md](./CONTRIBUTING.md)**
for the full submit → review → publish flow, naming rules, and the `meta.json`
schema.

Skill pull requests are reviewed by the registry owners listed in
[`.github/CODEOWNERS`](./.github/CODEOWNERS).
