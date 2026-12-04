# AI Error Log and Don'ts

> **Living document.** Every AI agent using this repository must read this file before starting work and must append to it whenever the user corrects a mistake.
> Rules in this file override general habits. If you are about to do something listed here, stop.

---

## 1. How to log a new mistake

Append a new entry at the TOP of Section 3 using this exact template. Keep it short and factual.

```markdown
### [YYYY-MM-DD] <Short title of the mistake>
- **Context:** What task was being done.
- **Mistake:** What the AI did wrong.
- **Symptom:** How it showed up (error message, bug, exploit, broken map).
- **Fix:** The correct approach.
- **Rule:** One-sentence rule to prevent recurrence. Start with "Always" or "Never".
- **Agent:** Model name (e.g. Claude, ChatGPT).
```

Logging rules:
- Never delete another agent's entry. Mark it `(superseded by <date> entry)` if a later entry replaces it.
- If the same mistake happens twice, promote its Rule into Section 2 (Permanent Don'ts).
- Do not log speculative or hypothetical mistakes. Only real ones that happened in this project.

---

## 2. Permanent Don'ts (anti-patterns)

### 2.1 Security
- **Never** trust values sent from the client (prices, damage, positions, currency, cooldowns, "isAdmin").
- **Never** put authoritative logic in a `LocalScript`.
- **Never** use `RemoteFunction:InvokeClient`.
- **Never** leave a remote without type validation and rate limiting.
- **Never** ship debug/admin remotes ungated.
- **Never** use `loadstring` or enable `LoadStringEnabled`.
- **Never** insert free models or toolbox assets without inspecting them for hidden scripts (`require(<id>)`, `getfenv`, obfuscated strings).

### 2.2 Luau
- **Never** use deprecated `wait()`, `spawn()`, `delay()`. Use the `task` library.
- **Never** use `game.Workspace.Part` dot-chains for objects that may not exist yet; use `WaitForChild` (client) or create them (server).
- **Never** call `Instance.new(class, parent)` with a parent argument; set `Parent` last.
- **Never** use `_G` / `shared` for module communication.
- **Never** silence type errors with `--!nonstrict` or blanket `:: any`.
- **Never** invent Roblox API members. If unsure, say so.
- **Never** connect events without a cleanup path.

### 2.3 Data
- **Never** call DataStore methods without `pcall` and retry.
- **Never** use `SetAsync` to update data that depends on the previous value; use `UpdateAsync`.
- **Never** let a player continue with default data after a failed load (it overwrites their real save).
- **Never** forget `game:BindToClose`.
- **Never** return `PurchaseGranted` in `ProcessReceipt` before the purchase is persisted.

### 2.4 Building
- **Never** create zero-thickness floors or walls.
- **Never** leave 1–3 stud gaps where players can get stuck.
- **Never** report a jump or obstacle as "working" without a play test.
- **Never** leave static parts unanchored.
- **Never** dump hundreds of unnamed parts directly into `workspace`.
- **Never** delete or overwrite the user's existing builds or scripts without explicit confirmation.

### 2.5 Agent behavior
- **Never** write or review domain code or rules without first loading the matching skills (`roblox-brain-local/skills/...` or skills installed in your host). Writing from memory produced wrong numbers in this repo once already.
- **Never** claim something was tested when it was not. State exactly what was and was not verified.
- **Never** output a "simplified" version of an existing script that silently removes features.
- **Never** rewrite large working systems when a targeted fix was requested.
- **Never** guess at the user's project structure; inspect it first (Explorer, `script_search`, file tree).
- **Never** hardcode asset IDs you have not verified exist.
- **Never** commit or publish secrets (API keys, tokens, `.ROBLOSECURITY` cookies, webhook URLs) to code or to this repository.

---

## 3. Incident log (newest first)

### [2026-11-28] Started building before the user finished discussing
- **Context:** Feriwala NPC in Bangla Tower; user was still describing the menu flow.
- **Mistake:** The agent edited Studio (created template, config, server and client scripts) before the user had said "start".
- **Symptom:** The user said the discussion was not finished and asked the agent to stop working until they finished.
- **Fix:** Stop, report what was created, and wait for explicit go-ahead before any Studio change.
- **Rule:** Always wait for the user to finish discussing and say "start" before creating or editing anything in Studio.
- **Agent:** Claude

### [2026-11-21] HUD text extended outside the panel art

- **Context:** Kanamachi Poke lobby and round HUD.
- **Mistake:** Text and icons were positioned against the full image rectangle while the panel PNG had transparent margins.
- **Symptom:** The owner saw status text outside the visible panel, and the coin display looked wrong.
- **Fix:** Inset the labels and icons using the visible panel area, constrain font sizes, and verify the result in desktop and phone simulation.
- **Rule:** Always measure the visible alpha bounds of UI art when laying out text and check the resulting HUD on the smallest supported viewport.
- **Agent:** Codex

### [2026-11-21] Lobby required Play opt-in

- **Context:** The owner asked for Kanamachi Poke players to press Play before joining a round.
- **Mistake:** The live Studio round flow used automatic enrollment and showed AFK/BACK for opting out.
- **Symptom:** Players could be included without pressing Play, and the owner found an AFK button in place of Play.
- **Fix:** Restore server-side Play/Leave queueing and gate match entry and voting on the queue.
- **Rule:** Always preserve the owner's approved opt-in flow unless they explicitly change it.
- **Agent:** Codex

### [2026-11-19] Z-fighting, a small portal swirl and a dropped-in VIP zone
- **Context:** Finished lobby for Kanamachi Poke.
- **Mistake:** Floor layers were stacked 0.04 stud apart, an octagon step was four overlapping boxes at one height, ring segments overlapped at the corners, and portal layers were 0.1 apart. The portal swirl was a small disc in the middle of a big arch. The VIP zone was a square placed on a round plaza. Every decorative part had collision on.
- **Symptom:** Owner saw flicker in many places, said the portal looked bad, and that the VIP zone looked "picked up and dropped there". Owner asked for collision proxies for performance.
- **Fix:** At least 0.1 stud between stacked tops, `UnionAsync` for overlapping pieces, a portal effect shaped like the full opening with nested bands, a VIP ring sector against the fence with steps and hedges, and decorative parts with collision off behind one invisible proxy per prop. Benches became `Seat`s.
- **Rule:** Always check stacked and overlapping faces for z-fighting, shape effects and zones to the structure and map around them, and give decorative props one collision proxy instead of per-part collision.
- **Agent:** Claude

### [2026-11-19] A cylinder helper without Shape produced huge boxes
- **Context:** Building the VIP ring sector with CSG.
- **Mistake:** The helper set the cylinder size but not `Shape = Enum.PartType.Cylinder`.
- **Symptom:** The booth came out square and extended past the fence. The readback showed unexpected bounds.
- **Fix:** Set `Shape` explicitly and read back position and a top-down screenshot after each CSG step.
- **Rule:** Always set `Shape` explicitly when a helper creates cylinders or balls, and read back CSG results before building on them.
- **Agent:** Claude

### [2026-11-19] Built a finished lobby without loading the building and lighting skills
- **Context:** Turning the Kanamachi Poke lobby greybox into a finished, colored lobby in Roblox Studio via MCP.
- **Mistake:** The agent built everything from SmoothPlastic and Neon with one flat palette, cube trees, a stacked-cylinder fountain, and Lighting.Brightness = 3 with four post effects, without loading `roblox-building` or `roblox-lighting`.
- **Symptom:** The owner said it looked too cartoonish, every part looked the same color, and the fountain had no logic.
- **Fix:** Loaded both skills, gave each prop real materials (WoodPlanks, Slate, Marble, Cobblestone, Fabric, Metal, Grass), varied the greens and wood tones, rebuilt the fountain as a hollow octagonal basin with tiered bowls and water particles, set Brightness 2.2 and kept three post effects.
- **Rule:** Always load `roblox-building` and `roblox-lighting` before final art passes, and give every prop a real material and its own tone instead of one flat palette.
- **Agent:** Claude

### [2026-11-19] Built a flat page when the user wanted an infinite whiteboard
- **Context:** User asked for a visual planning space to paste ChatGPT images and plan a game.
- **Mistake:** The agent built a scrolling HTML page with upload slots instead of a pan/zoom canvas.
- **Symptom:** User said they wanted a clipboard-like infinite space with mouse drag and zoom.
- **Fix:** Created a board from the Whiteboard artifact type and laid out the plan there.
- **Rule:** Always use the Whiteboard type when the user wants a board to paste images and plan visually; ask if the form is unclear.
- **Agent:** Claude

### [2026-11-18] Wrote core rules from memory without loading the available skills
- **Context:** Writing `core-rules/luau-coding-standards.md` and `core-rules/map-building-and-playability.md` for this repository.
- **Mistake:** The agent wrote both files from general knowledge and did not load the Roblox skills that were installed and present in `roblox-brain-local/` (security, datastores, performance, strict typing, building, networking).
- **Symptom:** Jump-gap table claimed 10-stud gaps were "safe" and 14 studs possible; default physics allows only ~8.7 studs of root travel. Ceiling, stair and path sizes disagreed with `roblox-building`. Sample shop code called `WaitForChild` on the server against its own rule and used a weaker cooldown instead of a token bucket. DataStore rules missed session-lock details, the no-yield `UpdateAsync` rule and staggered autosaves.
- **Fix:** Loaded the skills, compared them line by line, corrected the numbers (with the physics formulas), and rewrote the affected sections.
- **Rule:** Always load the matching skills before writing or reviewing rules or code in their domain, and check every number against them.
- **Agent:** Claude

### [2026-11-18] Example entry — template demonstration
- **Context:** Building a coin shop.
- **Mistake:** The client sent the item price in the `BuyItem` remote and the server trusted it.
- **Symptom:** Exploiters could buy any item for 0 coins.
- **Fix:** Client sends only `itemId`; server reads the price from a server-only `Catalog` module.
- **Rule:** Never accept prices, rewards, or damage values from the client.
- **Agent:** Template (not a real incident).

<!-- Add new entries directly under the "Incident log" heading, above all existing entries. -->
