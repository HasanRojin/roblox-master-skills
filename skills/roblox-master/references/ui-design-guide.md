# Bangla Tower — UI Design Skill (Hangout Style)

> **For any AI or developer building UI for the owner's Roblox games** (mainly **Bangla Tower**, a Bangladeshi-themed social hangout game).
> Read this whole file before building or changing any UI: shop, menu, profile, popup, HUD, settings, list, toast, and so on.
> Follow it unless the owner says otherwise. When you finish, go through the checklist in §14.
>
> **Where this comes from:** (1) the owner's approved **ATM UI** (light cards, Shade gradient, grey border), and (2) a deep analysis (2026-11-26) of the owner's other hangout game UI kit (Settings, Music, Donate, Shop, Info, Emote, Player list, Profile, click-on-player menu, Notification). Both use the same design language. This file explains that language so it can be rebuilt **from scratch**.
>
> Bangla summary for the owner: সব UI এক পরিবারের মতো দেখাবে। হালকা কাচের মতো উইন্ডো, সাদা কার্ড, ধূসর বর্ডার, নরম gradient। প্রোফাইল, ব্যানার আর বড় কার্ডে বাইরে থেকে বানানো সুন্দর ছবি ব্যাকগ্রাউন্ডে থাকবে। ছবি লাগলে AI মালিককে ChatGPT-র জন্য পুরো prompt লিখে দেবে।

---

## 0. Hard rules

1. **Build from scratch** with Roblox instances (Frame, CanvasGroup, TextLabel, TextButton, ImageLabel, UIGradient, UIStroke, UICorner, UIListLayout…).
2. **Never copy assets from the reference kit.** That kit belongs to another game. Do not copy its image IDs, icon IDs, decals, sounds, the 9-slice DropShadow image (`6014261993` / `6015897843`), or its custom font (`rbxassetid://16658221428`). Copy only the *ideas*: layout, proportions, colors, gradient recipes.
3. **No shadow images.** Shadows are layered frames (§5).
4. **Scale, not Offset**, plus aspect and size constraints, so the UI works on phone, tablet, PC and console (§10).
5. **Custom background images are welcome** (§9), but they must be **new images made for this game**. If an image is needed, write the owner a ready-to-paste ChatGPT prompt (§9.4). Do not use random free-model images.
6. Do only what was asked. No extra features.
7. Before changing an existing UI, back it up (see `BanglaTower.md` → work rules).

---

## 1. The look in one paragraph

Windows look like **frosted glass floating over the game world**. The world stays slightly visible through them. A thin **dark header strip** holds the title. The body is **light, semi-transparent white**. Inside are **white or light-grey cards**, each with an **8px corner, a 1px grey border and a soft top-to-bottom Shade gradient**. **Section bars** are flat grey (`#B4B4B4`). **Icon tab buttons** sit in a column *outside* the window on its left. A **red square X** sits top-right. Important cards (profile banner, stat tiles, "now playing", reward cards, VIP/gamepass rows) use a **custom background picture**, faded with a UIGradient and darkened at the bottom so white text stays readable. **Small popups** (confirm, notification, toast) use the same cards on a solid light panel. **Context menus** (click on a player) are **dark glass rows** with white icons.

---

## 2. Color system

### 2.1 Fixed colors (never change between UIs)

| Role | Hex | Notes |
|---|---|---|
| Glass header / window tint | `#272930` | Window frame, BackgroundTransparency **0.7** |
| Glass body | `#FFFFFF` | BackgroundTransparency **0.3** (frosted white) |
| Solid panel (small popups) | `#F4F5F8` | Opaque |
| Card / row / input | `#FFFFFF` or `#DCDCDC` | `#DCDCDC` rows sit on white glass |
| Section bar | `#B4B4B4` | Opaque, 8px corners |
| Neutral button / tab track | `#DCDCDC` | |
| Border stroke | `#969696` | 1px on almost everything |
| Icon-tab stroke | `#646464` | 1px on the left tab buttons |
| Title text | `#323232` | |
| Secondary text | `#646464` | |
| Body / bio text | `#505050` | Long paragraphs |
| Placeholder | `#A0A0A0` | |
| Dark surface (menus, banners) | `#121215` | Context-menu rows (transparency 0.3), banner fallback |
| Dark card | `#191A1F` / `#212227` | Stat tiles, "now playing" fallback |
| Text on dark | `#F7F7F8` (main), `#DCDCDC` (sub), `#C8C8C8` (muted) | |
| Confirm / ON | `#78C846` (stroke `#509628`) | OK, Buy, Read now, toggle ON |
| Close / danger | `#DC4646` (stroke `#AA2828`) | Close X, Close row, Later |
| Info / link blue | `#4D99E6` | Gift button, time-of-day chips |
| Strong action blue | `#335FFF` | "Join group" type buttons |
| Gold (Robux / premium) | `#FFE093` → `#646464` | Robux tiles; price text `#FFE093` |
| Gamepass row gold | `#D9A92B`-ish header + `#2E2E2E` body | VIP/gamepass rows (§7.9) |

**Rule:** every coloured button's stroke is a **darker shade of its own fill**.

### 2.2 Theme accent (changes for every UI)

The structure stays the same, but each UI gets an **accent** that fits its subject. The accent is used for the logo tile, the hero card, the active tab highlight, the avatar ring and small highlights. It is **not** used for confirm or close.

| Theme | Accent | Accent light | Accent stroke | Label on accent | Use for |
|---|---|---|---|---|---|
| Purple | `#5E56D5` | `#8078EC` | `#463EB4` | `#E1DEFF` | ATM, bank, money |
| Tea green | `#3FA06A` | `#64C48C` | `#2C7A4F` | `#DDF5E6` | Tea stall, food, nature |
| Warm amber | `#D9893A` | `#F0A95C` | `#A86524` | `#FFEBD6` | Shops, orders, cafe |
| Ocean blue | `#3A86D9` | `#5EA6F0` | `#2766AB` | `#DCEBFF` | Settings, info, profile |
| Rose pink | `#D9507E` | `#EE7AA0` | `#A83A5F` | `#FFE0EA` | Gifts, events, likes, love |
| Teal | `#2BA6A0` | `#52C7C1` | `#1E7D78` | `#D6F5F3` | Inventory, storage, upgrades |
| Chocolate | `#8A5A3C` | `#AE7A57` | `#663F27` | `#F3E3D6` | Wood, rustic, crafting |
| Bottle green + red | `#006A4E` | `#2E8B6E` | `#004D38` | `#D5F0E6` | Bangladesh / national, events (red `#F42A41` as small highlight only) |

How to pick:
1. **Match the subject** (tea stall → green or amber, donation → gold, profile → blue or pink).
2. **Don't reuse the last UI's accent** unless the owner asks.
3. If nothing fits, make a new theme: Accent light = accent ~15% lighter, Accent stroke = ~25% darker, Label on accent = very pale tint.
4. Tell the owner in one line which theme you used and why.

### 2.3 Gradient recipes ("colour grading")

All values below are exact. Use them as given.

| Name | Where | UIGradient |
|---|---|---|
| **Shade** | Every white/grey card, button, input, pill | Color `#C8C8C8 → #FFFFFF`, **Rotation -90**, no transparency. Lighter on top, slightly darker at the bottom. Name it `Shade`. |
| **Shade (coloured)** | Green/red/blue buttons | Same idea, `#CDCDCD → #FFFFFF`, Rotation -90. It multiplies over the fill. |
| **Hero** | Hero / balance card | `Accent light → Accent`, Rotation **15°–35°** (default 25). Stroke = Accent stroke. |
| **Gold tile** | Robux / premium tiles | Color `#FFE093 → #646464`, **Rotation 90** (gold top, dark bottom). Text `#FFE093` ExtraBold with its own Shade. |
| **Text shade** | Big titles on dark or photo backgrounds | Shade gradient on the TextLabel itself (`#C8C8C8 → #FFFFFF`, -90). It gives white text a soft 3D feel. |
| **Divider fade** | Thin `Line` frames (`#969696`, height ~1%) | Transparency `0:1, 0.1:0, 0.9:0, 1:1`, Rotation 0. Fades at both ends. |
| **Photo fade-up** | Background picture in a stat tile | On the ImageLabel: Transparency `0:0, 0.6:0, 0.9:1, 1:1`, Rotation **-90**. The image fades away toward the top. |
| **Bottom darkener** | Frame `#323232` laid over a photo | Transparency `0:0, 0.9:1, 1:1`, Rotation -90. Dark at the bottom, clear at the top, so white text at the bottom is readable. |
| **Side fade** | Picture behind an avatar in a row | Transparency `0:0, 0.8:0, 0.95:1, 1:1`, Rotation 0. The picture fades out to the right. |
| **Edge fade (both sides)** | Wide banner behind a bar | Transparency `0:1, 0.1:0.4, 0.5:0.2, 0.9:0.4, 1:1`, Rotation 0. |
| **Banner fade** | Profile banner | Color `#FFFFFF → #FFFFFF (0.65) → #323232`, Transparency `0:1, 0.25:1, 1:0`, Rotation 90. The bottom blends dark into the header. |
| **Left darken** | Card with a picture and text on the left | On the picture: Color `#000000 → #FFFFFF`, Rotation 0 (dark on the left). |
| **Mascot fade** | Character render at the side of a popup | Transparency `0:0, 0.4:0, 0.5:0.25, 0.6:1, 1:1`, Rotation 90. The bottom of the character fades into the card. |

---

## 3. Typography

- Font: **BuilderSans** only (`Font.fromName("BuilderSans", weight)`). For Bangla text Roblox uses a system fallback font. Keep Bangla lines short and test them on phone size.
- **ExtraBold**: window titles, display names, big numbers (money, prices, stats), section-bar titles, setting titles.
- **Bold**: buttons, tabs, menu rows, small values under stat labels.
- **SemiBold**: subtitles, descriptions, body text, @usernames.
- **Medium**: tiny meta text (join date, "loading…").
- `TextScaled = true` on short labels. For long text (bio, rules) use `TextScaled = false`, `TextWrapped = true`, `AutomaticSize = Y`, and a `UITextSizeConstraint`.
- Every scaled label gets a `UITextSizeConstraint` (MaxTextSize ~ 14–36) so text doesn't grow huge on PC.
- Inside buttons use `UIPadding` ≈ **0.22 scale**, or size the label to 80–90% of the button.
- Text hierarchy inside one card: **Title** (ExtraBold `#323232`, ~50% of row height) above **Description** (SemiBold `#646464`, ~27% of row height).
- Section labels on light backgrounds: **UPPERCASE** grey `#646464` (e.g. `SEND TO`, `AMOUNT`). Section bars (§7.4) use normal case.
- Text on photos or dark backgrounds: white `#F7F7F8`, often with the Shade gradient, and optional `TextStrokeTransparency 0.7–0.9` (very light outline).
- Numbers: always comma-format (`1,000`, `45,335,707`). Short form only in chips (`1K`, `10K`).

---

## 4. Window anatomy

### 4.1 Full menu window (Glass), for big menus: Settings, Music, Shop, Donate, Info, Inventory, Profile

```
ScreenGui (IgnoreGuiInset=false, ScreenInsets=CoreUISafeInsets, ZIndexBehavior=Sibling)
└── Window (Frame, centred, AnchorPoint 0.5,0.5, Size 0.57×0.57 scale, bg #272930, transparency 0.7, UICorner 8)
    ├── UIAspectRatioConstraint 1.4        ← wide window
    ├── UISizeConstraint max 900×900
    ├── UIScale                            ← open/close pop
    ├── Shadow1..3 (§5)
    ├── Header (top ~11%):  [Logo icon] Title / Subtitle ............ [extra btn][X]
    ├── Body (CanvasGroup, AnchorPoint 0.5,1, Position 0.5,1, Size 1×0.885)
    │     └── In (Frame #FFFFFF, transparency 0.3, UICorner 8)   ← frosted body
    ├── Page (CanvasGroup over the body, one per tab) → List (ScrollingFrame 0.97×0.98, UIListLayout pad 0.023 scale)
    └── TabRail (Frame outside the window on the LEFT, vertical UIListLayout of square icon buttons)
```

- **Header text** sits on the dark strip: Title ExtraBold white (height ~6% of the window), Subtitle SemiBold `#C8C8C8` (height ~2.7%), both left-aligned and starting right after the logo icon.
- **Header buttons** (top-right, in a horizontal UIListLayout, right-aligned): square (aspect 1), height ~8% of the window, 8px corners, icon at 60% size. Order from right: **Close (red)**, then extras such as Gift (blue `#4D99E6`), Refresh or Back (amber `#FFAA00`).
- **Tab rail** (left, outside the window): buttons are square, about 1/5 of the rail height, white at transparency 0.5, Shade gradient, `#646464` 1px stroke, 8px corners, icon at 65%. The selected tab gets a white highlight overlay at transparency 0.5 (`InSelect`) and full opacity. A tab can also live on the right side (e.g. "Donate to others").
- Inside a page, content is a **vertical list**: section bar → rows/cards → divider → next section bar.

### 4.2 Solid popup, for confirms, notifications, small dialogs (and the approved ATM look)

```
ScreenGui
├── Dim (TextButton, full screen, black, transparency ~0.5, no text) → click = close
└── Window (CanvasGroup, centred, Size ≈ 0.35×0.35 scale)
    ├── UIAspectRatioConstraint (popup ≈ 1.85 wide; ATM-type ≈ 0.82 tall)
    ├── UISizeConstraint (popup max 500×500; ATM max ≈ 480×585)
    ├── UIScale, Shadow1..3
    └── Panel (#F4F5F8, or #FFFFFF at transparency 0.3 for glass, UICorner 8–12, Border 1px #969696)
        ├── Header: [icon] Title ............ [X]
        ├── Content (optional mascot picture on the left, §9.2 C)
        └── Footer buttons (full-width row: Cancel neutral + OK green, side by side)
```

### 4.3 Side panel, for things used while playing (emotes, player list)

- Docked to the **right edge**, vertically centred: AnchorPoint `1, 0.5`, Position `0.995, 0.5`, Size ≈ **0.18 × 0.6** (emotes) or **0.5 × 0.6** at the top-right (player list + its popup).
- Title at the top, a **search box** under it, then a list of pill rows (`#DCDCDC`, Border, Shade, 8px). Tabs as an icon column on the panel's left side.
- No dim background (the player must keep playing).

### 4.4 HUD buttons (always on screen)

- A vertical column at the **left middle** of the screen: Size ≈ 0.06 × 0.43, aspect ≈ 0.23, max 500.
- Each button is square (aspect 1): **round** (UICorner 1,0 scale) `#DCDCDC` at transparency 0.5 with a `#646464` stroke, white icon at 50%.
- A floating label to the right of the button (SemiBold white, light stroke) can explain a temporary action (e.g. "Stop sync").
- The main menu button can be a **custom picture** (e.g. a speech bubble, §9.2 F).

---

## 5. Shadow (layered frames, no image)

Three black frames behind the window, `ZIndex 0`, centred on it and pushed **down**:

| Layer | Y offset | Extra size | Transparency | Corner |
|---|---|---|---|---|
| Shadow1 | +4px | +8px | 0.86 | 16px |
| Shadow2 | +6px | +16px | 0.92 | 20px |
| Shadow3 | +8px | +24px | 0.96 | 24px |

On glass windows the shadow can be lighter (add 0.04 to each transparency).

---

## 6. Card depth (the signature look)

Almost every card, row, button and input gets:
- `UICorner` **8px**. Pills, toggles and avatars use `UDim.new(1,0)` (fully round). Toggles use 25px.
- `UIStroke` named **Border**: 1px `#969696`, ApplyStrokeMode **Border**.
- `UIGradient` named **Shade**: `#C8C8C8 → #FFFFFF`, Rotation -90.

Cards on glass are `#DCDCDC` (opaque) so they read clearly. Cards on the solid panel are `#FFFFFF`.

---

## 7. Components

### 7.1 Buttons

| Type | Fill | Stroke | Text |
|---|---|---|---|
| Confirm / Buy / Read now | `#78C846` | `#509628` | white Bold |
| Close / Danger / Later | `#DC4646` | `#AA2828` | white Bold |
| Neutral / Cancel / "View" | `#DCDCDC` | `#969696` | `#323232` Bold |
| Info / Gift | `#4D99E6` | darker blue | white Bold |
| Header icon button | fill colour at transparency 0.3 | — | white icon at 60% |

All buttons get Shade, 8px corners and UIPadding ≈ 0.22. Big action buttons are **pills** (fully round). A price button shows the price inside (e.g. `Buy  ⓡ 150`).

### 7.2 Toggle switch (settings)

- Pill: Size ≈ 0.15 × 0.64 of the row, UICorner 25px, Shade.
- **ON**: fill `#78C846`, white round knob on the **right**, label "On" white Bold on the left.
- **OFF**: fill `#969696`, knob `#BEBEBE` on the **left**, label "Off" `#BEBEBE` on the right.
- Tween the knob position and colour (0.15 s, Quad Out).

### 7.3 Setting row

`[icon] Title / description ............ [toggle | value box | "View" pill]`
- Row: `#DCDCDC`, Border, 8px. Height ≈ 17% of the list's visible height.
- Icon: left, ~7.5% width, **flat dark icon** tinted `#323232` (ImageColor3).
- Title ExtraBold `#323232`; description SemiBold `#646464` under it.
- Numeric setting: a rounded value box on the right with a tiny "Max 16" label above it.
- Multi-choice setting (e.g. time of day): taller row (~33%) with a horizontal row of equal chips under the text (blue `#4D99E6`, selected one grey `#969696` or accent).

### 7.4 Section bar (collapsible category)

- Full width, height ≈ 8% of the list, `#B4B4B4` opaque, 8px corners.
- Title ExtraBold `#323232` on the left (~75% width).
- A small **down-arrow** button on the right (~7% width). Clicking it collapses or expands the rows of that section (rotate the arrow 180°).

### 7.5 Tabs

Two kinds:
1. **Icon tab rail** beside the window (§4.1). Use it for 2–5 pages.
2. **Segmented tabs** inside the window: track `#DCDCDC` + Border; a white **indicator** with Shade **slides** under the active tab (tween). Active text `#323232`, inactive `#646464`, Bold.

### 7.6 Inputs and search

- White card + Border + Shade, 8px. Placeholder `#A0A0A0`, typed text `#323232` SemiBold.
- Search box: full width at the top of a list, centred placeholder ("Search").
- An UPPERCASE grey label above the input when it is a form.
- Character counter for long inputs: "0 / 500".

### 7.7 List rows

`[round avatar or icon]  Title / sub-text ........ value or button`
- White or `#DCDCDC` row, Border, Shade, 8px. Lists use a vertical `UIListLayout` inside a ScrollingFrame with `AutomaticCanvasSize = Y`.
- Player rows: headshot (`rbxthumb://type=AvatarHeadShot&id=<userId>&w=150&h=150`), DisplayName Bold, @username SemiBold grey.

### 7.8 Grid tiles (products, emotes, rewards)

- `UIGridLayout`, 3 columns (cell ≈ 0.318 × 0.48, padding ≈ 0.012 × 0.026).
- Tile: 8px corners, picture centred at ~70%, name at the bottom (ExtraBold).
- **Robux / premium tiles**: Gold tile gradient (§2.3), a 3D illustration that **grows with the tier** (5 = a few coins … 10,000 = a treasure chest), price name `#FFE093`.
- **Emote / item tiles**: thumbnail on top (~62% height), name over a dark Bottom-darkener, optional custom background picture with Left darken. On hover or press, show a white overlay at 0.5 with "Buy" / "★ Favourite" buttons.

### 7.9 Feature / gamepass row (VIP, special rank)

Two-band card:
- **Top band** (~40%): accent or gold `#D9A92B` fill, 3D crown icon at the left, small Bold title + one-line SemiBold description in dark text, a "?" info button at the right.
- **Bottom band** (~60%): dark `#2E2E2E`. **Huge product name** in ExtraBold gold (`#F2C232`-ish) on the left, Robux icon + price ExtraBold gold, then a **green pill "Buy"** on the right.
- Border 1px, 8px corners. A header row above the list ("Gamepasses", Bold `#323232`) with a collapse arrow.

### 7.10 Hero card (balance / main info)

- Hero gradient (Accent light → Accent, 25°), stroke = Accent stroke.
- A soft white **Shine** circle in one corner (transparency ~0.9).
- Small label in *Label on accent*, big number in white ExtraBold.
- Optional: a custom picture on the right side (coin pile, tea cup…) with Side fade.

### 7.11 Modal (confirm popup inside a window)

- Dark overlay **inside the window**: black, transparency **0.45**.
- Centred white card: round avatar or icon with a **2px accent stroke**, title ExtraBold, body SemiBold grey, then **Cancel** (neutral) + **OK** (green) side by side.

### 7.12 Notification popup (rules, news, "read now")

- Solid or glass popup, aspect ≈ 1.85, max 500.
- Header: bell icon tinted `#323232` + title ExtraBold + red X.
- Body: a **mascot picture on the left ~45%** (character render, §9.2 C) with Mascot fade, and the message text on the right ~57% (SemiBold `#646464`, centred).
- Footer: one green pill "Read now" (plus an optional red "Later").

### 7.13 Toasts

- Stack at the **top-right**, `UIListLayout` with 10px padding, width **250–360px**.
- Toast = white CanvasGroup card: 5px coloured **left strip** (green `#78C846` success, red error, accent for info), icon or avatar, title Bold, message SemiBold, and a thin **timer bar** at the bottom that shrinks linearly to 0.

### 7.14 "Now playing" card (music)

- Full-width card, height ~1/3 of the page, dark `#191A1F` with a **custom abstract background** (dark waves, §9.2 E), 8px corners.
- Song title ExtraBold white centred, artist SemiBold `#C8C8C8` under it, a progress bar (track white at 0.6, fill white) with time `00:00` / `05:00` at both ends.
- Under it: a section bar "In queue" and the queue list (or an empty-state line in `#646464`).

### 7.15 Empty states and loading

- One centred SemiBold `#646464` line ("No songs in the queue.", "No bio yet.").
- While loading: "Loading…" in Medium `#C8C8C8` at the top-right of the header.

---

## 8. Profile UI (the most important social screen)

There are **three levels**. Build them in this order of importance.

### 8.1 Full profile window (open from "View profile" or Settings → Profile)

Glass window (§4.1), split into a **banner** (top ~45%) and a **light body** (bottom ~55%).

```
┌──────────────────────────────────────────────────────────┐
│ [BANNER PICTURE: scene image, Crop, Banner fade]   Joined 2025 [X] │
│   ╭──────╮                                                │
│   │avatar│  DisplayName ✔ ⓟ          ← ExtraBold white, biggest text
│   │circle│  @username                 ← SemiBold #DCDCDC
│   ╰──🇧🇩─╯  📍 Dhaka                  ← tiny, white
│            100 Friends | 100 Followers | 100 Following   ← number ExtraBold + label SemiBold
├──────────────────────────────────────────────────────────┤
│ Donated: 100 | Raised: 100            ← ExtraBold #323232 one-liner
│ [⏱ Minutes][💰 Donated][❤ Likes][🔥 Streak]  ← 4 stat tiles in one row
│ [VIP][Admin][Dev][✔] badges ..........  [ Add friend ]  ← badge icons left, action pill right
│ ───────────────── divider ─────────────────
│ Bio text (SemiBold #505050, wraps)
│ Favourite people: polaroid clothesline picture with 4 avatars "hung" on it
└──────────────────────────────────────────────────────────┘
```

Exact proportions (from the reference):
- **Avatar**: headshot, ~23% of the window width, **fully round**, 1px `#C8C8C8` stroke (or 2px accent). Centred at x ≈ 0.155, overlapping the bottom of the banner. **Country flag emoji** badge at the avatar's bottom-right (~25% of the avatar size).
- **Name block** starts at x ≈ 0.32, width 0.65: DisplayName row ~10% of the window height (with inline Verified / Premium icons that only show when true), @username ~6%, location ~4.5%, follower line ~5.5%.
- **Stat tiles**: 4 tiles in a horizontal list (each 24% wide, 1% gap), height ~25% of the body list. Each tile = custom background picture (Photo fade-up) + dark Bottom-darkener frame + 3D icon on the left (~21% width) + label ExtraBold white + value Bold `#DCDCDC`, both with Shade.
- **Badges**: a row of small 3D badge icons (Admin, Developer, Verified, VIP, Community, Content-creator), each shown only when the player has it.
- **Action buttons**: neutral pills on the right ("Add friend", "Edit profile" on your own profile).
- **Bio**: SemiBold `#505050`, max 500 characters, with an editable version (GuiBio + counter) on your own profile.
- **Favourite people** section (optional, fun): a decorative picture (polaroid photos on a string) with up to 4 avatars placed inside the photo frames, each with a tiny caption ("My friend").

### 8.2 Quick player card (click a name in the player list)

A compact **dark context card** that opens right next to the player list (top-right of the screen), ~38% of the list panel's width:
- **Header row** (~15% height): headshot (left, ~27% width), DisplayName Bold `#F7F7F8`, @username Medium `#DCDCDC`. Behind the avatar sits a **small scene picture with Side fade**, so the header looks like a mini banner.
- **Action rows** (each ~8.5% height, 2px gap): dark `#121215` at transparency 0.3, white flat icon (~7.5% width) + label Bold white: *View profile · Send Robux / Gift · Add friend · View avatar · Report*.
- **Last row = Close**: `#DC4646` at transparency 0.3 with a white X.
- No border, no Shade on dark rows. Rows just stack.

### 8.3 Click-on-a-player-in-the-world menu

A wide **glass bar** at the bottom-centre of the screen (Size ≈ 0.7 × 0.35, aspect ≈ 3.3):
- The player's **DisplayName** floats above the bar (ExtraBold white).
- **Row 1**: icon buttons (rounded rectangles with a white 1px stroke, white icon + small caption under it): *Profile · Add friend · View avatar · Sync animation*, a small "Like!" heart button on the far left and the red X on the far right.
- A thin divider, then a **question line** ("Where do you want to carry them?") with a row of choice slots under it.
- The background can be a wide scene picture with Edge fade (both sides).

---

## 9. Custom images (backgrounds, banners, mascots, 3D icons)

The owner loves this part. **Custom pictures are what make the UI feel premium.** Use them on purpose, not everywhere.

### 9.1 Where to use a custom picture

| Place | Picture type | How it sits |
|---|---|---|
| Profile banner | Scene of the game world | Top 45% of the profile, `ScaleType Crop`, Banner fade |
| Stat tiles, reward cards | Scene or object close-up | Full tile, Crop, Photo fade-up + Bottom darkener |
| Player row / quick card header | Small scene | Behind the avatar, ~31% of the row, Side fade |
| "Now playing" card | Abstract pattern | Full card, Crop |
| Notification / info popup | Mascot character render (transparent PNG) | Left side, Fit, Mascot fade |
| Robux / product tiles | 3D object illustration (transparent PNG) | Centre at 70%, Fit |
| Badges, stat icons, section icons | 3D glossy icon (transparent PNG) | Fit, 50–80% of its box |
| Info page headers, "game name" cards | Wide scene with the game logo or title | Full width, Crop, rounded 8px |
| "How to" help (like / favourite) | Two screenshots: **PC** and **phone** | Show the PC one or the phone one depending on the device (§10) |
| Main HUD menu button | Custom shaped icon (speech bubble, tea cup…) | ImageButton, Fit |
| Fun sections | Decorative illustration (polaroids on a string, bunting) | Full width, Crop |

**Do not** put pictures behind dense text lists, settings rows or inputs. Those stay clean (white or grey cards).

### 9.2 Picture types and their style

**Overall image style (owner's rule):** pretty, polished, **semi-realistic**, like good in-game screenshots of a modern hangout map with nice lighting. **Not too cartoonish, not childish, no flat clip-art.** Every picture is **new and made for this game**. Never reuse an image or asset ID from another game or from the reference kit (it can cause copyright or moderation problems).

- **A. Scene picture (banner or background).** Best: a **real screenshot of the Bangla Tower map** taken in Studio (tea stall, river with a boat, mosque, village road, mango/jackfruit trees, rickshaw stand), at golden hour or a bright day, with no UI and no players in it (or posed avatars). This needs no ChatGPT: the AI can set the camera and use `screen_capture`, or the owner takes the screenshot. Painted versions can come from ChatGPT (prompt A below).
- **B. Avatar group shot.** 2–4 Roblox avatars posed together in the map (for "community" or "about" banners). Take it as a screenshot in Studio.
- **C. Mascot character render.** One stylised Roblox-style avatar, full body, **transparent background**, waving or pointing. Used in notifications and info popups.
- **D. 3D glossy icon.** Colourful soft-3D icons with highlights (shield, wrench-and-hammer, green check, VIP card, people, clock, heart, fire, coins, crown, tea cup). Always a **transparent background**, centred, with a little padding.
- **E. Abstract pattern.** Dark navy with soft curved waves or bokeh, for music and media cards.
- **F. Decorative illustration.** Polaroid photos on a string, festival bunting (Pohela Boishakh colours), alpona floral border, kite string, etc.
- **G. Flat UI icon.** Simple one-colour glyphs (X, arrow, gear, search, person, bell). Prefer Roblox's built-in/Material-style icons tinted with ImageColor3 (`#FFFFFF` on dark/coloured buttons, `#323232` on light rows). Ask for new ones only when needed.

### 9.3 Image specs

| Type | Size (px) | Background | Notes |
|---|---|---|---|
| Wide banner / scene | 1024 × 512 (2:1) or 1024 × 576 | Opaque | Keep important things in the centre: Crop cuts the edges |
| Stat / reward tile background | 512 × 512 | Opaque | Leave the lower third calm (text goes there) |
| Mascot render | 1024 × 1024 | **Transparent PNG** | Full body, centred, feet near the bottom |
| 3D icon | 512 × 512 | **Transparent PNG** | ~10% padding around the object |
| Abstract pattern | 1024 × 512 | Opaque | Dark, low contrast, so text stays readable |
| Tier illustration (coins → chest) | 512 × 512 each, one per tier | **Transparent PNG** | Same camera angle and lighting for the whole set |

Roblox caps uploads at 1024 px on the longest side. PNG for transparency, JPG/PNG for scenes.

### 9.4 How the AI asks the owner for a picture

When a UI needs a picture that does not exist yet:
1. Finish the UI with a **placeholder** (solid colour of the right shade plus the gradient already set up), so it works now.
2. Give the owner, in Bangla, **one short line** saying what the picture is for and where it goes, then a **ready-to-paste English prompt for ChatGPT** in a code block (one block per picture). Fill in the template below. Never leave a placeholder like `[subject]` unfilled.
3. The owner makes the picture in ChatGPT and gives the file back (drops it in the chat or puts it in the project folder).
4. The AI uploads it (Studio MCP `upload_image`/`store_image`, or asks the owner to upload it in Studio's Asset Manager and send the ID), sets `Image = "rbxassetid://<id>"` on the placeholder and checks it on phone and PC size.
5. Save every uploaded ID with a short note in `BanglaTower.md` (which UI, which picture), so it can be reused.

**Prompt templates** (copy, fill in, give to the owner):

A. Scene / banner
```
Create a wide 2:1 landscape image (1024x512) for a Roblox game UI banner.
Scene: [specific place, e.g. "a small Bangladeshi village tea stall beside a river, wooden bench, clay cups, a boat on the water, banana and mango trees"].
Style: high-quality realistic 3D render like a beautiful in-game screenshot of a modern Roblox hangout map, natural soft daylight or golden hour, cinematic colour grading, slightly blurred background (shallow depth of field), clean and not busy. NOT cartoonish, NOT childish, no flat illustration.
Keep the centre of the image clear and the lower third calm and darker so white text can sit on top.
No text, no logos, no watermark, no UI elements, no people's real faces.
```

C. Mascot character (transparent)
```
Create a 1024x1024 PNG with a fully transparent background.
A single stylish modern Roblox avatar (layered-clothing style, like a trendy hangout-game avatar), full body, standing and [waving / pointing to the right / holding a cup of tea],
wearing [e.g. "a green-and-red panjabi" / "a lungi and white t-shirt" / "a school uniform"], friendly expression.
High-quality realistic 3D render with soft studio lighting, detailed fabric, centred, feet near the bottom edge, a little empty space around the character. Not cartoonish or childish.
No background, no shadow on the ground, no text, no watermark.
```

D. 3D icon (transparent)
```
Create a 512x512 PNG with a fully transparent background.
A single glossy 3D icon of [object, e.g. "a steaming clay tea cup (bhaar)" / "a golden VIP crown" / "a red heart" / "a pile of gold taka coins"],
as a polished, glossy 3D app-icon style render (premium, realistic materials and highlights, like modern 3D UI icons), with a subtle bottom shadow on the object itself. Not cartoonish or childish.
Centred with about 10% empty padding on every side. No text, no background, no watermark.
```

D2. Tier set (same style, several sizes)
```
Create [N] separate 512x512 PNG images with fully transparent backgrounds, all in the same glossy 3D style, same camera angle and lighting:
1) [smallest, e.g. "3 gold coins"] 2) [...] ... [N]) [biggest, e.g. "an open treasure chest overflowing with gold coins"].
Each object centred with 10% padding. No text, no background, no watermark.
```

E. Abstract pattern
```
Create a 1024x512 abstract background for a music player card in a game UI.
Dark navy/charcoal (#121215 to #1E2A44), soft curved light waves flowing from the right, very subtle glow, low contrast, smooth.
No text, no objects, no watermark.
```

F. Decorative illustration
```
Create a 1024x512 illustration for a game UI section: [e.g. "four empty white polaroid photo frames hanging from a thin rope with small wooden clothespins"],
on a [plain light grey / transparent] background, realistic soft 3D render style, clean edges, centred, no text, no watermark. Not cartoonish.
```

H. Help screenshots: do **not** generate these. Take real screenshots of the Roblox like/favourite buttons on **PC** and on **phone**, cropped to a thin strip (≈ 1024 × 220).

### 9.5 Setting a picture up in Roblox

- `ImageLabel` inside a `CanvasGroup` (or with its own UICorner) so the corners are clipped.
- `ScaleType = Crop` for scenes and patterns (fills the box, cuts the edges). `Fit` for icons, mascots and tier art.
- Add the fade (UIGradient on the ImageLabel) and, if text sits on it, a separate dark overlay Frame with the Bottom darkener **above** the picture and **below** the text (ZIndex: picture 1, overlay 1–2, text 2–3).
- Keep `ImageTransparency = 0` and do the fading with UIGradient transparency.
- Thumbnails of players: `rbxthumb://type=AvatarHeadShot&id=<id>&w=150&h=150` (round avatars), `type=AvatarBust` for bigger portraits, `type=Avatar` for full body. Do not use the old `roblox.com/headshot-thumbnail` URLs.

---

## 10. Mobile, tablet and PC

### 10.1 Sizing rules

- Everything in **Scale**, with `UIAspectRatioConstraint` on windows, square buttons and avatars, plus `UISizeConstraint` max sizes so nothing gets huge on big monitors.
- `ScreenGui.ScreenInsets = CoreUISafeInsets` (keeps UI out of the notch and Roblox's top bar), `IgnoreGuiInset = false`, `ZIndexBehavior = Sibling`.
- **Thin details scale with the screen** (this is what makes the reference look crisp on every device): one LocalScript multiplies every UICorner offset, UIStroke thickness, ScrollBarThickness and UITextSizeConstraint.MaxTextSize by
  `scale = math.clamp(viewport.X / 1366, 0.5, 1)`, stores the original value in an attribute (`BaseCornerOffset`, `BaseStrokeThickness`…), and re-runs on `ViewportSize` change. Do the same in our UIs (one shared module).

### 10.2 Device layout

Detect with the viewport, not only `TouchEnabled`: `isPhone = UserInputService.TouchEnabled and math.min(viewport.X, viewport.Y) < 500`.

| | PC (≥ 1000 px wide) | Tablet | Phone (short side < 500 px) |
|---|---|---|---|
| Full menu window | 0.57 × 0.57, aspect 1.4, max 900 | 0.7 × 0.7 | **0.86 × 0.86**, still aspect 1.4 (it fills the landscape screen) |
| Popup | 0.35, max 500 | 0.45 | 0.6 |
| Side panel (emotes) | 0.18 wide | 0.24 | 0.3 |
| Tab rail | outside the window, left | same | same (still fits because the window is wide) |
| Min touch target | 32 px | 40 px | **44 px**, and leave 6–8 px gaps |
| Key hints | show `[F]`, `[R]` chips | hide | hide; show "Tap" text instead |
| Help pictures | PC screenshot | PC screenshot | phone screenshot |
| HUD column | left middle | left middle | left middle, kept clear of the thumbstick (bottom-left) and the jump button (bottom-right) |

- Never put buttons in the bottom-left (thumbstick) or bottom-right (jump) corners on phones.
- On phones, long text uses `TextScaled = false` + a MaxTextSize so it doesn't shrink to nothing. Test at **375 × 812** (Device Simulator, phone landscape) and at **1920 × 1080**.
- Gamepad: every button must be selectable (`Selectable = true`, sensible `NextSelection*`), and the close button reacts to **B**.

---

## 11. Motion

- `TweenService`, default **Quint Out** for windows and **Quad Out 0.15 s** for small things (toggles, hovers).
- **Open**: UIScale `0.85 → 1` + CanvasGroup `GroupTransparency 1 → 0` (~0.3 s). Glass windows fade their background transparency in as well.
- **Close**: the reverse, then `Visible = false`.
- Opening one menu closes the other full menus (only one big window at a time).
- Tab switch: indicator slides; the page fades in (GroupTransparency 0.2 → 0).
- Section bar: the arrow rotates 180°, the rows collapse.
- Buttons: on press, UIScale 1 → 0.95 → 1. Hover (PC): background transparency slightly lower.
- Toasts: slide in from the right and fade; the timer bar tweens linearly to 0; then fade out.

---

## 12. Bangla Tower flavour

- It's a **hangout** game: UI should feel friendly and social, not like a bank. Profiles, likes, friends, music and gifts are the heart of it.
- Use Bangladeshi themes in pictures and small details: tea stall, rickshaw art patterns, river boats, mosques, village roads, desi fruit trees, Pohela Boishakh red-and-white, alpona motifs, the bottle-green-and-red flag colours for national events.
- Labels can be English, Bangla or Banglish, but keep the **same language within one UI**. Short words on buttons.
- Currency is **Taka** (৳ icon or a custom 3D taka coin icon).

---

## 13. Naming and structure (so other scripts and AIs can find things)

- Each UI system follows `BanglaTower.md` → "organised": one folder per service with the system name.
- Name parts by their job in English: `Window`, `Header`, `Title`, `Subtitle`, `Close`, `TabRail`, `Page_<Name>`, `List`, `Row_<Name>`, `Shade`, `Border`, `Shine`, `Background`, `Overlay`, `Avatar`, `Mascot`.
- Templates for repeated rows live in a `Templates` folder and are cloned by the script.
- Build UI in Studio (instances) when it is mostly static; build in code only when it is generated (lists). Either way, follow this file.

---

## 14. Checklist before finishing a UI

- [ ] BuilderSans only, correct weights; every scaled label has a UITextSizeConstraint
- [ ] Window type is right: glass (big menu), solid (popup), side panel, or HUD
- [ ] 3-layer frame shadow, no shadow image
- [ ] Every card/button: Shade gradient + Border stroke + 8px corners (pills fully round)
- [ ] Green = confirm, red = close; accent fits this UI and is not the same as the last UI (told the owner which and why)
- [ ] Header: icon + title/subtitle + red X; Dim or X closes; only one big window open at a time
- [ ] Custom pictures only where §9.1 says; each has the right ScaleType and fade; text on pictures has a dark overlay
- [ ] Missing pictures: placeholder in place + ChatGPT prompt given to the owner; uploaded IDs noted in `BanglaTower.md`
- [ ] Scale sizes + aspect/size constraints; thin-detail scaling script active
- [ ] Tested at phone size (375×812 landscape) and PC (1920×1080); nothing in the thumbstick/jump corners; touch targets ≥ 44 px
- [ ] Open/close pop + fade (Quint Out)
- [ ] No IDs, images, sounds or fonts copied from the reference kit
