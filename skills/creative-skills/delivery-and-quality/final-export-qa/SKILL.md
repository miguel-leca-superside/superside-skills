---
name: final-export-qa
description: Pre-flight a deliverable before it ships — color space, bleed, resolution, file naming, and link checks. Use as the last technical gate before final files go to the client, catching the errors that are embarrassing to send.
---

# Final Export QA

The technical pre-flight. Different from brand QA — this catches the *mechanical* mistakes that ruin a handoff.

## Instructions

1. **Identify the channel** (print, web, social, broadcast) — it sets the spec.
2. **Check the essentials:**
   - Color space correct for the channel (CMYK vs. sRGB)
   - Bleed and safe margins present for print
   - Resolution meets the target (DPI / pixel dimensions)
   - File names follow the convention; no `final_final_v3`
   - Every embedded link and QR resolves
3. **Report pass/fail** per check with the exact fix for any failure.

## Output

A pre-flight report. Blocks the handoff if any critical check fails. Reports only — never edits the file.
