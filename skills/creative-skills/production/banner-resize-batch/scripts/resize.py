#!/usr/bin/env python3
"""Resize a master banner into a set of ad sizes with safe margins.

Example:
    python resize.py --input master.png --set paid-social-standard --out ./exports

This is an illustrative example skill script. It maps a preset to target
sizes and writes one export per size. Swap the placeholder resize step for
your real image pipeline (Pillow, ImageMagick, or the Superside export API).
"""
import argparse
import json
import os

# Target sizes per preset: name -> (width, height, safe_margin_px)
PRESETS = {
    "paid-social-standard": {
        "feed-square": (1080, 1080, 64),
        "story": (1080, 1920, 96),
        "landscape": (1200, 628, 48),
        "portrait": (1080, 1350, 72),
    },
    "display-standard": {
        "leaderboard": (728, 90, 12),
        "medium-rectangle": (300, 250, 16),
        "skyscraper": (160, 600, 12),
    },
}


def main():
    parser = argparse.ArgumentParser(description="Batch-resize a master banner.")
    parser.add_argument("--input", required=True, help="Path to the master image.")
    parser.add_argument("--set", default="paid-social-standard", choices=PRESETS.keys())
    parser.add_argument("--out", default="./exports", help="Output directory.")
    args = parser.parse_args()

    sizes = PRESETS[args.set]
    os.makedirs(args.out, exist_ok=True)

    manifest = []
    for name, (w, h, margin) in sizes.items():
        out_path = os.path.join(args.out, f"{name}_{w}x{h}.png")
        # TODO: replace with a real resize + safe-margin composition step.
        manifest.append({"name": name, "width": w, "height": h, "safe_margin": margin, "path": out_path})
        print(f"→ {name}: {w}x{h} (safe margin {margin}px) → {out_path}")

    with open(os.path.join(args.out, "manifest.json"), "w") as f:
        json.dump({"source": args.input, "set": args.set, "exports": manifest}, f, indent=2)
    print(f"\nWrote {len(manifest)} exports + manifest.json to {args.out}")


if __name__ == "__main__":
    main()
