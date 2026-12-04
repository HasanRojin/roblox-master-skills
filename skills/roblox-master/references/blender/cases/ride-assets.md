# Ride Assets project record

Updated 2026-11-30. Project folder: `F:\RideAssets\RideAssets`. Review place: `3D model`. Verify the connected place and Edit context before changing anything.

## Completed and staged

- `FOX` was the pilot, with an editable Blend, 1024 × 1024 albedo, and 9,650-triangle FBX in `models\FOX\new`. The user accepted the existing version. Keep it as-is. It was present in `Workspace.NewRides.FOX` during batch 1.
- First batch: `PINK_FOX`, `BLUE_FOX`, `YIN_CAT`, `YANG_CAT`, and `SLIPPER`. Each has its own `models\<NAME>\new\<NAME>.blend`, `<NAME>.fbx`, and `<NAME>_Albedo.png`. The Blend keeps named editable parts and a packed texture. The FBX is a single textured mesh. All five Blend and FBX files were reopened and checked for their packed 1024 × 1024 albedo. The FBX vertex and triangle counts were read after reimport.
- The five review models are separate children of `Workspace.NewRides`. Each has an anchored, non-colliding `RideMesh` primary part, a ground-level pivot, and a `RiderAnchor` attachment at the riding position. Roblox forward is `-Z`. Live Studio inspection confirmed size and loaded textures. The review place is a baseplate without the riding system. The user approved the appearance of the first batch.
- Review files are `models\RideAssets_Batch01_Preview.jpg` and `models\RideAssets_Batch01_Workspace.rbxl`. Compare the front and profile renders before revising or replacing uploads.

| Model | FBX geometry vertices | UV-split vertex estimate | Triangles | Width × height × length (studs) | Mesh ID | Albedo ID |
|---|---:|---:|---:|---|---:|---:|
| PINK_FOX | 3,172 | 3,879 | 6,200 | 4.97 × 3.70 × 6.35 | 97221439977506 | 115969028413436 |
| BLUE_FOX | 3,168 | 3,886 | 6,200 | 5.37 × 3.55 × 6.93 | 76474059406602 | 122397351092795 |
| YIN_CAT | 2,087 | 2,546 | 4,050 | 2.68 × 2.20 × 4.50 | 136874096464224 | 72036272869102 |
| YANG_CAT | 2,087 | 2,546 | 4,050 | 2.68 × 2.20 × 4.50 | 123635311398330 | 101107932026409 |
| SLIPPER | 916 | 1,177 | 1,800 | 2.66 × 1.23 × 6.21 | 116982939759714 | 97464008200076 |

## Second batch and complete set

The user approved the appearance of the first five and requested the remaining five. `CLOVER`, `CARDS`, `SAKURA`, `STARS`, and `SHARKY` now have verified editable Blender files, packed FBX exports, and standalone 1024 × 1024 albedos in their corresponding `models\<NAME>\new` folders. All five were imported into the same Studio review place with separate Mesh IDs and texture IDs. The first five and the pilot retain their previous placements. The full set contains 11 models under `Workspace.NewRides`.

The latest local place is `models\RideAssets_Complete_Workspace.rbxl`. The second-batch contact sheet is `models\RideAssets_Batch02_Preview.jpg`. The earlier Studio files are checkpoints. Gameplay integration, ride testing, publishing, and visual approval of the second batch are pending.

| Model | FBX geometry vertices | UV-split vertex estimate | Triangles | Width × height × length (studs) | Mesh ID | Albedo ID |
|---|---:|---:|---:|---|---:|---:|
| CLOVER | 1,287 | 1,506 | 2,550 | 3.87 × 0.69 × 5.55 | 74522403857769 | 138744498460401 |
| CARDS | 1,000 | 1,640 | 1,960 | 6.52 × 2.74 × 5.82 | 118268499052904 | 132212980240266 |
| SAKURA | 2,021 | 2,583 | 3,950 | 5.50 × 1.34 × 5.27 | 73835900689205 | 104704413355391 |
| STARS | 1,795 | 1,848 | 3,550 | 5.17 × 2.58 × 5.23 | 115653461899593 | 89948068090431 |
| SHARKY | 3,432 | 4,737 | 6,500 | 6.47 × 2.53 × 6.24 | 99634903803583 | 89772949019690 |

`SHARKY.blend` has five separately editable baby shark collections. The static review model combines them with the main body into one MeshPart. If the game needs independent motion, use the Blender collections to export the babies separately and inspect the actual riding controller first. Evaluate Blender object transforms before duplicating the baby geometry, then inspect every duplicate from the front and side.

## Import checks for this project

- Blender 5.1 FBX exported with `apply_unit_scale=False`, `apply_scale_options='FBX_SCALE_NONE'`, `global_scale=.01`, and `axis_forward='-Z'`, `axis_up='Y'` matched the Blender numeric dimensions in Studio. The pilot export before the scale adjustment imported 100× too large. Read the `MeshPart.Size` before placement.
- The first batch used the built-in Studio Importer with Add to Workspace on and the temporary wrapper's Upload to Roblox off. Studio still imported and assigned separate mesh and texture assets under the selected owner. Read exact part names, dimensions, mesh IDs, and texture IDs back, then move each mesh under its own named Model. The imported pivot carried an axis conversion rotation. Verify that each final pivot faces forward and sits on the ground.
- Inspect curved sweeps from the side. A reference axis that changed near vertical twisted the cat tail rings. A consistent cross-section axis corrected both cats. Use continuous UV gradients for tail tips and painted texture detail where it can replace extra geometry.


