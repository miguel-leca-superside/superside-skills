---
name: figma-cleanup
description: Audit a Figma file and list cleanup actions — detach stray instances, rename unlabeled layers, and purge unused styles and components. Use before handing a file off to another designer or to a client.
---

# Figma Cleanup

A tidy file is a fast file. This skill produces a cleanup punch-list before handoff.

## Instructions

1. **Scan the file structure.** Walk pages, frames, and layers.
2. **Flag the mess:**
   - Layers with default names (`Frame 42`, `Rectangle 7`)
   - Detached or overridden instances that should be components
   - Unused styles, components, and hidden layers
   - Off-grid or off-token spacing values
3. **Group by effort.** Sort findings into `quick wins` and `needs judgment`.
4. **Produce the punch-list** with a location for each item, so the designer can act without hunting.

## Output

A prioritized cleanup checklist. This skill reports actions; it does not edit the file automatically.
