# Shop food Tool assets

Updated 2026-12-01. Source folder: `F:\ShopFoodAssets`. Review place: `3D model`. Studio saved review version 17.

## Source and Studio layout

- `ShopFoodAssets.blend` has eight named Collections with separately editable parts, a local grip marker per food, and packed 1024 × 1024 sRGB albedos. Individual folders contain the Bengali shop reference, standalone albedo, and single-mesh FBX. `ShopFoodAssets.fbx` is the batch import. `ModelPreview.jpg` pairs front three-quarter and side views.
- `Workspace.NewShopFoods` contains eight non-colliding anchored models, each with one `FoodMesh` and a base-level pivot. `ServerStorage.ShopFoodTools` contains eight Tool templates that reuse the same mesh and texture IDs. Each template has one unanchored, massless, non-colliding MeshPart named `Handle`, a `GripPoint` attachment, and matching `Tool.Grip`. Shop and consumption scripts are separate features.
- Checked all eight Blender collections and reimported all nine FBXs. Every export had one material and UV map per mesh, with embedded color images. Counts: ChocolateBar 1,416, Lollipop 464, GreenMangoPickle 1,088, CoconutNaru 360, SesameKhaja 364, Chanachur 480, CreamBiscuits 1,472, MangoIceCream 576. The set totals 6,220 triangles. The existing 18 seat and 11 ride review models remained in place.

## Repeatable checks

1. Give each food an authored grip target at the part a hand can physically grasp. For ice cream and lollipop, use the point on the stick. In Studio convert that target to the MeshPart center's local coordinates using the pre-normalization imported pivot. The shelf pivot can be independently lowered to the bounding box bottom. A `GripPoint` marker is useful for authoring and measuring the contact. The actual `Tool.Grip` controls equip orientation.
2. Render Bengali packaging copy with complex-script shaping. This Windows Python environment lacked Pillow RAQM, so WPF `FormattedText` with Nirmala UI rendered the exact Bengali text to transparent PNGs for compositing. Keep the strings, such as `ঝাল চানাচুর` and `ক্রিম বিস্কুট`, exact and check the rendered conjuncts. A simple texture atlas with edge-extruded islands kept each food to one MeshPart/material and allowed fine details such as sesame, foil, and printed type without extra polygons.
3. The earlier Seat/Ride Blender FBX settings again matched Studio dimensions within 0.0001 stud: global scale 0.01, unit scaling off, `FBX_SCALE_NONE`, `-Z` forward and `Y` up. Studio Import Preview had Upload to Roblox off for the wrapper, Add to Workspace and Anchored on, and the owner selected. Read back all eight MeshPart sizes and distinct asset IDs before regrouping.
4. In Studio Play, equip each template through the real R15 Humanoid and verify the `RightGrip` hand-to-Handle joint. Let the hold pose settle before judging orientation. Sampling 0.16 seconds after rapid switching mixed transition and settled poses in this test. About 0.68 seconds exposed the steady pose. Check small and thin handle shapes in person as well. The ice cream, achar jar, and naru were visually checked on the R15 avatar. All eight equipped with the grip marker at the joint.
5. In Play Client, `ContentProvider:PreloadAsync` on the actual MeshParts reported Success for all eight mesh and eight image dependencies. The earlier call that passed raw mesh ID strings reported failures for every mesh despite successful rendering. Cross-check with `MeshPart.MeshSize` and a viewport capture before deciding whether a mesh failed to load.

## Mango chutney sachet revision

The user replaced the mango achar jar with a thin, single-serving pouch with a torn corner and the Bengali label আমের চাটনি. Keep price off the color texture so the game can set prices. The approved concept had a temporary printed ৫ টাকা badge. Use the price-free albedo for production.

- Review version 18 replaced only the jar display and Tool template with MangoChutneySachet. The current batch has eight props and 5,996 triangles. The replacement uses one 864-triangle mesh, one packed 1024 × 1024 albedo, and measures about 0.499 × 0.737 × 0.096 stud. The pouch and chutney remain separately editable inside collection 03, with a grip target in the lower half.
- To preserve the approved front lettering and illustration, remove the price on the albedo artwork before UV mapping. Keep the pouch seal and torn edge as geometry so both front and profile match the design. Compare the baked texture and rendered front, profile, and back.
- The updated source blend, individual FBX and batch FBX reopened successfully. The display and Tool share the same mesh and image. The real R15 equip joint, front-facing label and upright tear were verified during Play. The old jar standalone source export still exists in the original item folder.
