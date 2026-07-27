---
name: banner-resize-batch
description: Generate every size variation of a master banner (social, display, story) with correct safe margins and export presets. Use when adapting one approved design into a full set of ad sizes without redoing layout by hand.
license: Proprietary
---

# Banner Resize Batch

High-volume resizing is the most repetitive job in production. This skill turns one master into a full size set, consistently.

## Instructions

1. **Take the master.** Confirm the source file and the target size set (default: the Superside "Paid Social Standard" set — see the script).
2. **Map the layout.** Identify the logo, headline, body, CTA, and hero image so they can be repositioned per aspect ratio rather than naively scaled.
3. **Run the batch.** Use the bundled script to produce each size with the correct safe margins:

   ```bash
   python scripts/resize.py --input master.png --set paid-social-standard --out ./exports
   ```

4. **Review the tight ratios.** 1:1 and 9:16 always need a human glance — flag them for the designer instead of assuming they're fine.

## Output

A folder of correctly sized, safe-margin-respecting exports, one per target size, plus a manifest of what was produced.

## Notes

- The script never edits the master; it only writes to the output folder.
- Sizes and safe margins live in `scripts/resize.py` so the preset can be tuned in one place.
