# Blender to Roblox Studio

Read this before turning a reference image into a Roblox 3D prop or Tool, and before revising a model that was already imported from Blender.

## Reference-based 3D props and Tools

When the user asks to turn an approved reference image into a Roblox 3D prop or Tool, model the geometry explicitly in Blender, including by writing and running a Blender Python script. Use the image for proportions, silhouette, materials, and texture. Do not use prompt-to-3D generation or substitute a Roblox Part assembly. Keep the editable .blend source, export a textured FBX, import it as a MeshPart in the intended Studio place, and verify the MeshId, size, and reference-facing views. When replacing an older draft, verify the imported MeshPart before removing that draft. For an equippable Tool, use the imported MeshPart as Handle and check the grip in Play.

## Reimport existing Blender models

- For a revision to an already imported model, use Studio's **Reimport** on the existing Model. Check the configured, device-local source path. Keep one stable FBX path and consistent object names and hierarchy. Use **Reimport → Configure → Save and Reimport** to set a new source path when needed. [Roblox Reimport](https://create.roblox.com/docs/art/modeling/reimport).
- Record the model pivot, custom attachments, existing props and old names before updating. Reimport updates matching names and can add new meshes. Old names missing from the FBX remain in Studio. Inspect the tree, remove replaced pieces within the request, and anchor new static parts. Compare attachment world transforms after Reimport because a mesh's bounds or origin may shift.
- Check the original model still has its placement and expected mesh/texture IDs. Inspect both relevant sides, verify collisions and textures in Play when supported, then read back Edit state. An upload or importer success indicator covers only its own operation.

## Project records

Read the matching record in `cases/` before similar work. Each lists sizes, settings and lessons from a finished build.

| Work | Record |
|---|---|
| Rural food stall, clay stove, separate food meshes | `cases/chitoi-pitha-stall.md` |
| Realistic portable food props, vendor NPC, carry tray | `cases/jhalmuri-vendor.md` |
| Ride or mount meshes, Blender FBX export, batch import | `cases/ride-assets.md` |
| Seat or chair meshes, editable Blender and FBX files | `cases/seat-assets.md` |
| Low-poly grocery props and hand-held food Tools | `cases/shop-food-assets.md` |

Image prompts and `bpy` script rules: `D:/Game Development Master Skills/ai-prompts/image-and-3d-asset-prompts.md`.
