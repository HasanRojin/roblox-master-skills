---
name: roblox-master
description: >
  Start a Roblox or game-development session with the full master-skills setup. Use when the user types /roblox-master,
  or says "roblox master", "start roblox session", "load master skills", "গেম শুরু করো", "মাস্টার স্কিল লোড করো", at the
  beginning of any new game or Roblox project, before any design, scripting or map work. Loads the repository rules and
  the session flow; it does not copy or install anything.
---

# Roblox Master: session starter

This skill is the single entry point for the Roblox master-skills setup. It loads the repository rules and the session
flow. The individual skills stay installed in the personal skills folder and are picked up automatically when a task
matches their descriptions, so this skill does not load every skill's full text.

## Steps

1. **Read the repository rules.** Open these two files:
   - `D:\Game Development Master Skills\CLAUDE.md`
   - `D:\Game Development Master Skills\UNIVERSAL-BOOTSTRAP.md`
   If a file cannot be read, say so and stop. Do not guess its contents.

2. **Check what is installed.** Follow the steps in the `project-setup` skill (list the personal skills folder, compare
   against `project-setup/references/manifest.md`). Report only the summary: how many recommended skills are installed,
   and the names of any that are missing. Do not copy anything here; ask first if something is missing.

3. **Confirm the session flow.** Tell the user in two or three lines:
   - the phases: discussion, then plan, then work;
   - that skills load on demand when a task matches them;
   - that no code or map work starts until a plan is agreed.

4. **Ask for the first task.** Ask what the user wants to build or fix. Do not start coding in this turn.

## Rules

- Before any map, building or art pass, load `roblox-building` and `roblox-lighting`, and follow the art-pass rules in `core-rules/map-building-and-playability.md` section 5a.
- Do not load the full text of every skill. Load a skill only when the agreed plan needs it.
- Do not change files or install anything in this skill. Installation belongs to `project-setup`, and only after a yes.
- Keep the summary short. The user wants to start working, not read a report.
- Before starting a similar NPC or shop task, read `references/npc-shop-build-log.md`. It lists what was built before, where each part lives, and the rules learned from it.
- Before building or changing any UI (shop, menu, profile, popup, HUD, toast), read `references/ui-design-guide.md` and follow its checklist.
- Before making a new R15 animation, read `references/animation-guide.md` (posed rigs + pose solver method) and reuse an animation from its table when one fits.
- For Roblox Classic clothing, read the matching skill in `D:\Game Development Master Skills\skills\clothing\`: `roblox-sari` (covered-waist sari and blouse), `roblox-open-waist-sari` (visible waist), `roblox-panjabi` (panjabi, pajama, men's clothing). For a couple set, use one for each garment.
- Before modeling a prop or Tool in Blender, or reimporting a Blender model into Studio, read `references/blender/blender-to-studio.md` and the matching project record it lists.
- Read these files only when the task needs them, not at session start.
