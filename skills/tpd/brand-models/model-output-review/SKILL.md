---
name: model-output-review
description: Review brand-model image outputs for brand fidelity and generation artifacts, labeling each pass or fail with reasons. Use after a batch of brand-model generations to filter usable assets from off-brand or broken ones before they reach a designer.
---

# Model Output Review

Generation is cheap; bad output is expensive downstream. This skill is the filter.

## Instructions

1. **Take the batch** of generated images and the brand reference.
2. **Check brand fidelity** — color, logo treatment, style, and product accuracy against the reference.
3. **Check for artifacts** — warped text, extra fingers, melted edges, watermarks.
4. **Label each output** `pass` / `fail` with a one-line reason, and tag common failure modes so the training set can be improved.

## Output

A labeled review of the batch (pass/fail + reason) and a short summary of the most common failure patterns.
