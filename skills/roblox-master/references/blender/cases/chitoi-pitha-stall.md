# Chitoi and bhapa pitha stall

Use this case for a rural Bangladeshi stall modeled in Blender, revisions to the installed pitha stall, and individual food meshes for future Tools. The jhalmuri prop preview is a finish reference for this project.

## Read the references and build the stall

- Read the current brief and all food references before modeling. Use the corrected design when a spoken ingredient or food name is corrected. Use the top view for layout and the cook-side and low views for direction, height, seating and contact. Generated reference sheets may disagree between angles. Treat their geometry as visual guidance and decide a coherent scale from the stall and intended rig.
- Keep the roofless chowki, cooking and serving props separate. Reserve room for the user's Roblox NPC and retain the NPC_Seat attachment in revisions. Keep both stove mouths and their fuel accessible from the cook side.
- Model three tapered clay supports around each stove rim. Seat the mold or pan on the support tips and leave open gaps between them. Make a raised clay floor inside the firebox so the wooden platform cannot be seen through the fuel opening. Check the supports, cookware contact and wood resting position from a low cook-side view. The current stall uses unlit wood and open gaps. The user will handle fire effects separately.
- Check real object silhouettes and contact before assigning texture. Map each plank's length, side faces and cross-cut ends deliberately. Align grain along each board, use appropriate end grain, keep scale consistent around bevels, and vary the samples across boards. Make the clay wrap match at its UV seam and check the mouth and lip transitions. Inspect the actual textured mesh at grazing and close angles with enough light to reveal stretching and seams. One overhead render misses side defects.

## Food variants and portable assets

- Plain chitoi is low and slightly oval with moist cream rice batter, irregular steam pores and a lightly cooked rim. Egg chitoi retains the porous chitoi rim and has set egg white and a pale yellow yolk. Bhapa is taller, granular and matte. The coconut-and-gur variant has visible coconut shreds and gur patches. The gur-only variant has gur patches and plain rice grain around them. Compare side silhouettes and top surfaces together so each reads independently.
- If a food may become a Tool, start with one MeshPart per piece. Place separate instances on the serving tray. Provide one standalone FBX per variant with a predictable pivot, its own UV map and a dedicated texture. Embed the PNG in the FBX and provide the PNG alongside it. A tray or stall atlas must never be required for the standalone mesh. Verify each FBX by importing it alone and checking the mesh, texture and pivot. Implement a Roblox Tool or grip only when requested.
- Keep lighting and geometry simple enough for the game target. The four current pieces each use 640 triangles and one 1024 px color map. Treat those counts as case measurements and adapt future budgets to the new asset.

## Update the existing Studio model

- Use the [Reimport workflow](../blender-to-studio.md#reimport-existing-blender-models) for the existing Workspace.ChitoiPithaStall. Compare against the current model before changing it. Preserve the root pivot and the NPC marker's world transform. Check that obsolete joined food meshes and old FuelAndEmbers parts are absent after Reimport. Check newly added foods and fuel for anchoring and intended collisions.
- Review the real Studio scene from the tray and the cook side. In Play, preload the MeshPart instances and confirm the four textures load independently. Check the current Edit tree after ending Play. The current editable model, preview and individual FBXs are under the Chitoi Pitha Stall folder in the local workspace. Read the actual Reimport configuration to identify its linked FBX.
