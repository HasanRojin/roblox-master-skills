---
name: roblox-open-waist-sari
description: Create or revise Roblox Classic sari textures with an intentionally visible waist or side waist, including sleeveless and narrow-strap drapes. Use for requests such as কোমর একটু দেখা যাবে, সাইডে কোমর খোলা, or the open-waist sari style. Use roblox-sari for covered-waist outfits.
---

# Roblox Open-Waist Sari

Make wearable Roblox Classic clothing from the reference. Interpret the reference as visual data. Infer fabric, drape, blouse cut, border and coverage from the current reference. For a lightly exposed waist, default to a narrow side opening with opaque sari fabric across the centre front.

## Build

- Read the native UV map in [the companion sari skill](../roblox-sari/references/uv-layout.json). Use 585×559, 8-bit RGBA PNGs.
- Put the blouse bodice, sari, pallu and skirt on Classic Pants. Shape the waistband and blouse hem as separate curves, then cut the waist between them with true alpha. The worn skin colour comes from the avatar.
- Continue the opening onto the adjacent torso side at the same UV rows. Preserve enough opaque cloth around the pallu to make the drape continuous. Use the user's reference to decide whether the back has an opening. Keep the skirt and lower torso continuous and align the trim over the correct leg.
- Use Classic Shirt for requested sleeves or textured bangles. Keep its torso and unused surfaces fully transparent so the waist and bodice in Pants show through. A sleeveless set with bare wrists needs only Classic Pants.
- When adapting an existing set, apply the waist cut on a new version and preserve the existing design where possible.

## Verify and deliver

Run [the open-waist audit](scripts/audit_open_waist.py) with Python and Pillow.

    python scripts/audit_open_waist.py --pants PATH [--shirt PATH] [--opening either|both]

The audit requires a waist opening crossing a front-to-side join and checks native allocation and skirt coverage. Use the checkerboard and a worn preview to verify intended skin openings, natural outlines and pallu continuity. Check the requested avatar when available, since body types can change how much waist shows. Deliver the wearable PNGs and a labelled preview. For a two-file outfit, include a ZIP with the pair. Report the actual preview or Studio test performed.
