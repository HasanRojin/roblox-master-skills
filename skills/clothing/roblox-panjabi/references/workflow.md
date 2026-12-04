# Production workflow and known corrections

## 1. Classify and extract reference information

Default Panjabi maps to Classic Shirt. Pajama maps to Classic Pants. A full sari maps to a coordinated pair when requested. Both canvases are585x559, but lower nets are arms for Shirts and legs for Pants. Never reuse one alpha as the other.

Read the photo's base colour, textile, collar, front opening, closure, embroidery, sleeve/cuff work, pockets and accessories. Extract the design, not the photo's mannequin, background or studio reflections. For original sets make distinct visual constructions rather than ten colour swaps.

## 2. Use the correct assets

| Asset | Role |
| --- | --- |
| shirt-approved.png | Approved front scale, neckline, hands and branding |
| shirt-alpha.png | Exact alpha; white opaque, black transparent, gray partial |
| uv-guide-GUIDE-ONLY.png | Face alignment only; black outlines never enter a wearable file |
| style-gamcha.png | Layered checked uttoriyo/gamcha continuity |
| style-wrap-coat.png | Curved decorative coat layer with sleeves and back |
| style-charcoal.png | Dark cotton must retain weave and soft folds |
| pants-white-approved.png | Small rounded white folds, light gray shading, closed black shoes |
| pants-alpha.png | Transparent torso, completely covered legs/soles |

Inspect the actual PNGs; transparent areas may be displayed white or black by a viewer. Read alpha values rather than inferring transparency from displayed colour.

## 3. Make sources

Generate a front textile panel or clean swatches at high resolution using an available image tool. A front source should be orthographic, edge-to-edge cloth, no silhouette, person, text or UV grid. Make neckline holes only via the native mask at assembly.

Use cotton/linen grain and diffuse folds. Shiny bands from photographic lighting are not needed. Removing glare must not remove all textile detail. For white pajamas, use small rounded/scalloped horizontal and diagonal soft folds like the bundled approved Pants image; the earlier long vertical drapes were rejected. Do not add embroidery to a plain white request.

Use large enough object-free source crops for body and sleeves. Tiny crop enlargement produces coarse burlap or partial plackets repeated on arms/back. Pattern motifs must remain readable on a128x128front or64x128sleeve. Downsample and inspect instead of promising source-resolution detail on native faces.

## 4. Assemble native faces

See uv-layout.json. Match colour/material across adjacent faces. Add about1px paint bleed, while preserving the template's fixed positions. Shirt neck crosses the y74 UP/FRONT seam. Do not raise the whole neck opening into UP. A placket extending most of the native front may look oversized; use the approved sample's scale.

Paint back/side layers independently: no front buttons, pockets or placket on the back. Continue scarf/coat/vest across shoulder and side faces. Add cuff trim where present in the reference. The basic assembler creates the base; it does not author these design features for you.

For Pants keep body torso transparent by mask and every leg/sole face opaque. Use the existing shoe artwork as default. White cloth ends above the black shoe strip; no transparent foot band. Sari lower artwork may change the cloth region, but must cover feet unless instructed otherwise.

Apply alpha last with finalize.sh. Never display the gray mask as artwork, draw a checkerboard, use black for transparency or export the entire unused canvas transparent. Keep unused white canvas and2.94 outside wearable faces. Guide overlay is separate.

## 5. Targeted repairs

Preserve unaffected approved pixels. Footwear preservation can be checked with validate.py --same-shoes-as ORIGINAL.png. When replacing only small rectangular regions in ImageMagick, `-define compose:outside-overlay=false -compose Src` preserves outside pixels including hidden RGB in transparent areas. A full-canvas Over composite may clear hidden RGB even when visually unchanged.

Reset `-compose Over` after a Blend operation before using `-border`; otherwise the border may reuse Blend settings and wash out the cloth. If the base was optimized to grayscale, set `-colorspace sRGB` before composing coloured embroidery so blue does not turn gray.

## 6. Check and deliver

Validate native format, exact mode-specific alpha, all mapped face coverage, white unused samples and branding presence. On a colour-specific embroidery check retained colour too. Inspect actual typography, seams, fold quality, neckline, hand exposure and back/sleeves separately; metadata checks cannot prove visual quality.

Proof alpha over a coloured background in a PREVIEW only. Never supply that JPEG as the wearable file. Use one folded PNG per design by default. Make a clean preview, and ZIP the wearable PNGs with previews and a short README. Exclude guide overlays and diagnostic proof images from the wearable list. Use `package.py` for a strict wearable/preview inventory.

Do not claim Studio avatar testing without actually testing. If external upload is requested/previously authorized, preserve existing history on a new branch; do not overwrite main merely because uploads are authorized. Deliver working download links and say what was actually checked.
