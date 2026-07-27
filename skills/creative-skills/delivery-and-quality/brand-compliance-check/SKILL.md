---
name: brand-compliance-check
description: Run a design through the brand checklist — logo clear-space, color tokens, type scale, and legal footers — and flag violations before human review. Use as the automated QA gate a deliverable must pass before it goes to internal or client review.
---

# Brand Compliance Check

The automated gatekeeper. It catches the mechanical brand errors so human reviewers can spend their attention on craft and ideas.

## Instructions

1. **Load the brand rules.** Pull the client's rules from their Brand Brain, or fall back to the bundled [checklist](references/checklist.md) if none is available.
2. **Inspect the deliverable** against each rule category:
   - Logo: clear-space, minimum size, approved variant, no distortion
   - Color: only approved tokens; flag any off-palette values with the nearest approved match
   - Type: approved families, weights, and scale steps
   - Legal: required footers, disclaimers, and trademark marks present
3. **Produce a report**, not a fix. For each issue: the rule, where it occurs, the severity (`block` / `warn`), and the suggested correction.
4. **Gate the handoff.** If any `block`-level issue exists, mark the deliverable "not ready for review" and list what must change.

## Output

A pass/fail report with a line per violation. This skill never edits the design — it only reports, so a human stays in the loop on every change.

## See also

- `references/checklist.md` — the default brand checklist used when no client rules are found.
