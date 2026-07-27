---
name: train-brand-model
description: Prepare and validate an image dataset for fine-tuning a client brand model — caption, dedupe, and check for rights and coverage gaps. Use when standing up a new brand image model and the training set needs to be clean before a run.
license: Proprietary
---

# Train Brand Model

Garbage in, garbage out. This skill makes sure the training set is clean, licensed, and representative before any GPU time is spent.

## Instructions

1. **Inventory the assets.** Count the candidate images and group them by type (product, lifestyle, logo, packaging).
2. **Check rights.** Every image needs a clear usage right for model training. Flag anything with unknown or restricted licensing and exclude it.
3. **Dedupe.** Remove near-duplicates so the model doesn't overfit to a handful of hero shots.
4. **Caption consistently.** Apply the caption convention (subject, setting, style, brand cues). Consistency matters more than length.
5. **Assess coverage.** Report gaps — angles, contexts, or product lines that are under-represented — so the team can source more before training.

## Output

A validated, captioned dataset manifest plus a coverage-and-rights report listing what was excluded and why.

## Non-goals

- This skill does not run the fine-tune. It prepares and gatekeeps the data.
- Never include an asset with unresolved rights, even if it would improve coverage.
