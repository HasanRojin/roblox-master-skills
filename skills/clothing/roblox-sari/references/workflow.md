# Assembly and seam reference

## Photo to native files

Inspect blouse sleeve cut, neck, requested waist coverage, pallu shoulder/hip, trim width and motif spacing. Use the photo for colour, not a fixed example palette. Distinguish warm photographic lighting from garment colour; rose pink should not become orange.

Inspect the closest bundled pair for geometry/alpha. Generate complete sari-body/leg artwork and matching sleeves-only artwork with explicit ownership. If a generator emits 1283×1226 or another size, measure source islands and remap each face to the UV JSON. The source waistband bar may be narrower than the torso strip; stretching it across all faces caused incorrect registration.

Discard a redundant waist bar when upper already provides the correct covered waist. The native helper copies all torso faces from upper to Pants, leg faces from lower to Pants, and only selected sleeve faces to Shirt. It preserves visible source RGB except explicit one-pixel edge bleed. Cuffs must already be at the correct native height; it does not rescale cuffs or transform an arbitrary generated atlas.

## Pallu direction and continuity

Body FRONT: (231,74,128,128), last row y201. For front-local u:
- u<64: maps to right-leg FRONT (217+u,355), viewer-left.
- u>=64: maps to left-leg FRONT (308+u-64,355), viewer-right.

Example: pallu ending at body x244 (u13) descends near right-leg-front x230, not opposite-leg x321. Measure the endpoint in the current art; u13 is not universal.

To repair a wrong-side border, isolate the actual trim artwork, continue its width/direction around edges, and restore clean pleats on the other leg. Do not duplicate an entire skirt tile with all its flowers. Once placement is correct, matching the hip row and blending the next 4–8px of cloth may soften a restart. Do not repeat the lower flower wall around a knee.

Inspect body edge pairs at matching y74..201:
F231↔R228; F358↔L361; B427↔L424; B554↔R165.
Each side strip contains four 64px faces separated by 2px gutters; do not split 262px into four 65.5px faces. Match UP/DOWN caps too.

For white/dark seam complaints, first diagnose actual edge alpha, face registration, fabric/trim colour, and viewer/body joint lines. Keep canvas and native coordinates fixed. Apply local 1–3px outward colour bleed only where needed; never globally enlarge/shrink the atlas or move the neckline.

## Helper usage

Requires Python and Pillow. Resolve all paths relative to the loaded skill location.

```text
python scripts/sari_uv.py separate --upper UPPER.png --lower LOWER.png --out-dir out --stem sari
python scripts/sari_uv.py separate --upper BODY.png --lower SKIRT.png --sleeves SLEEVES.png --out-dir out --stem sari
python scripts/sari_uv.py audit --shirt out/sari-shirt.png --pants out/sari-pants.png
```

Use the same --sleeve-length short|long and --waist covered|exposed on both commands. Sources must be registered native RGBA PNGs. The audit checks Shirt torso/outside-sleeve alpha, required sleeve/leg cloth, neck opening, body holes and covered waist. It reports hip/body edge colour errors as diagnostics; these are not a universal aesthetic pass/fail. A correct alpha mask is not proof of an attractive design or a continuous gold border.

## Studio check

Discover current tools, instance/place and intended test models. Preserve unrelated outfits. Local preview files can go under a new directory in the active Studio version's content/textures when supported, referenced by rbxasset://textures/<directory>/<file>. Preload and verify fetch success. Local paths are not uploaded asset IDs. No unrequested upload/publication.

Check front for diagonal-to-hip continuity and blouse ownership, side for waist/trim/forearm alpha, back for wrap continuity. Use the supplied avatar if present; an R6 block dummy alone can conceal fit errors. Account for R15 joints.

If Studio is minimized and discovery is empty, restoring the existing window may restore MCP. Follow the installed computer-use instructions. Do not kill Studio or edit settings files. If a setting must be enabled by the user, follow the setup skill's handoff. Deliver finished native files even when rendering is unavailable, and state that testing limit.

## Targeted requests

- কোমর ঢাকা: restore opaque cloth around front/side/back; preserve head/hand alpha.
- কোমর দেখা: only when requested, connect a natural front/side opening below the blouse and beside the pallu. Preview the actual avatar; an isolated diamond may look accidental and broad exposure may exceed the request.
- হাতার নিচে স্বচ্ছ: rebuild the cuff at its real end and clear forearm/wrist/DOWN cap; never paint skin.
- Shirt/Pants মিশেছে: move all body art into Pants and clear the entire Shirt torso, not only its centre.
- চারদিকে ২–৩px: measured island-edge bleed, not global ratio changes.

Bundled pink and green pairs are this user's previously checked native examples. They are not mandatory colours and do not prove that a future result has been tested. For couples match textile hue and ornament vocabulary, while retaining each garment's own alpha rules. Do not use a sari torso mask on pajama-only Pants.

