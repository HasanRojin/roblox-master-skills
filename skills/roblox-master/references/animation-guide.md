# Roblox Animation Guide: "Posed Rigs + Pose Solver" method

**মালিকের জন্য:** নতুন কোনো অ্যানিমেশন লাগলে এই ফাইলটা AI-কে দাও, আর সাথে লেখো:

> এই গাইডের নিয়মে `<জিনিসের নাম>`-এর অ্যানিমেশন বানাও। `<কীভাবে নড়বে, ধাপে ধাপে>`

যেমন: "আগে প্যাকেট ছেঁড়ে, তারপর মুখের কাছে আনে, একটা কামড় দেয়, ২ বার চিবায়, হাত নামায়।" যত ধাপ বলবে, তত ভালো হবে। AI-টার Roblox Studio-তে কোড চালানোর ক্ষমতা (Studio MCP) থাকতে হবে।

নিচের অংশ AI-এর জন্য, তাই ইংরেজিতে। শেষে পুরো কোড দেওয়া আছে।

---

## 0. Instructions for the AI

You are making an R15 animation for a Roblox game. The owner is not a programmer: talk to them in simple Bangla, keep replies short. The owner likes the results of this method because the motion looks realistic. Follow it exactly.

Core idea: **do not guess poses by eye and do not use an AI animation generator.** Calculate each important pose with math on a real avatar, so the hand or prop really reaches its target. Then make a smooth curve through those poses, bake 16-29 rigs (one rig = one keyframe), and convert the rigs to one KeyframeSequence.

Rules:
- Build one animation at a time. Let the owner check it before the next, unless they ask for several together.
- Never publish the game. Do not change DataStore or purchase code.
- One ChangeHistory recording per change.
- Max 2 tries on the same failing tool call, then tell the owner plainly.
- Reuse an existing animation when it fits (table in section 7).
- Tools work on click (`Tool.Activated`). Do not add HUD buttons.

## 1. What you need

| Thing | Where (Bangla Tower, placeId 130424560600245) |
|---|---|
| `PoseRigs` (rigs to KeyframeSequence) | `ServerStorage/TeaStallShopSystem/AnimationTools/PoseRigs` |
| `PoseSolver` (pose math, smoothing, baking) | `ServerStorage/TeaStallShopSystem/AnimationTools/PoseSolver` |

In another place: make a Folder `AnimationTools` in ServerStorage with two ModuleScripts of those names and paste the code from sections 9 and 10.

Everything runs in **Edit mode**. `PoseSolver.NewRig()` loads the real avatar of the logged-in Studio user. Never fit to a blocky default rig: that was 0.5 studs off on a real avatar.

## 2. Workflow

1. **Write the story first.** List the moments with times: start hold, approach, anticipation, contact, reaction, return. Real movement has all of these.
2. **Decide who moves.** Usually the right arm (`RightUpperArm`, `RightLowerArm`, `RightHand`) and `Head`. Add the left arm or `UpperTorso` when it helps. Leave the legs out so walking keeps playing.
3. **Solve the contact poses** with `PoseSolver.Solve` (section 3).
4. **Build the key list** `{ {time, pose}, ... }`, first and last = the hold pose.
5. **Bake** 16-29 frames with `PoseSolver.Bake` (section 5).
6. **Look once:** one screenshot of the rig row from the front and the side. Fix hidden props, broken wrists, hands inside the head.
7. **One playtest:** play it on the live character, and measure the prop-to-target distance at the contact time. Good = under about 0.05 studs.
8. **Owner uploads** the KeyframeSequence (right click, Save to Roblox, owner = the game's group) and gives the ID. Put it in the Config.
9. **After upload, ask, then delete the rigs** in `Workspace/AnimationPoses`. Keep the KeyframeSequence in `AnimationSources`.

## 3. Solving a pose

A pose is `{ [part name] = Vector3 degrees }`, meaning Transform = `CFrame.Angles(x, y, z)`. Missing joints are at rest.

Useful formulas (`p` = part CFrames from `FK`; HumanoidRootPart is the identity and looks toward -Z):

```lua
-- tool handle in the right hand
handle = p.RightHand * RightGripAttachment.CFrame * tool.Grip:Inverse()
-- small thing in the left hand
piece  = p.LeftHand * LeftGripAttachment.CFrame * CFrame.new(0, -0.05, -0.12)
-- the mouth
mouth  = p.Head * Vector3.new(0, -0.3 * Head.Size.Y / 1.2, -Head.Size.Z / 2)
```

The `cost` function returns a number; smaller is better. Add up:
- **Position:** `(point on the prop - target).Magnitude^2 * 20`. This is the strongest term.
- **Direction:** `(1 - handle.UpVector:Dot(wantedDirection)) * 0.2 to 0.7`.
- **Natural pose:** the solver already adds a small penalty (`2e-6` to `5e-6`) for moving far from the start pose. So the **start pose must already look natural**.

Tips:
- Limit every joint to a human range: upper arm X -30..140, Y and Z about -45..45, elbow X 0..140, wrist about -35..35.
- Solve in a chain: the "near" pose first, then the "contact" pose starting from it. Otherwise the arm jumps between two different solutions.
- Move the head toward the food too. Positive Head X looks up, negative looks down.
- For food that gets smaller with each bite, check the **last** bite also.
- Two-handed actions: check that the second hand does not hide the prop. Under the chin works well.

## 4. What makes it look realistic

- **Anticipation:** a small move the other way before the main one (pull back 0.1 s before offering).
- **Overlap:** joints do not all arrive together; the head reacts slightly before or after the hand.
- **Contact hold:** after contact, hold for about 0.1 s with a tiny extra head movement.
- **Follow-through:** food is pulled away with a small wrist twist and the head turns a little.
- **Chewing:** 2-3 small head nods, about 5 degrees, with alternating tilt (Z +3, -3).
- **Asymmetry:** add 2-10 degrees of head turn or tilt. Perfectly straight looks robotic.
- **Timing:** approach 0.35-0.45 s, contact at 0.5-0.6 s, total 1.2-2.4 s. Fast in, slow out.
- **More frames around the fast part** (every 0.06 s) and fewer in the slow part (every 0.1 s).
- **Start and end = the tool hold pose** (`PoseSolver.Hold`), so nothing snaps.
- Add small effects at the contact time in code: sound, crumbs, the prop getting smaller, a tongue.

## 5. Baking

`PoseSolver.Bake(name, keys, times, opt)` makes a row of rigs 4.5 studs apart in `Workspace/AnimationPoses/<name>` and the KeyframeSequence at `opt.SaveTo`.

- `times`: the frames. Include every key time.
- `opt.Markers`: `{ [0.55] = "Bite" }`. The time must be in `times`.
- `opt.At`: position of the first rig. `opt.Prop(rig)`: puts a preview prop on the hand.
- `opt.SaveTo`: the path of a folder that already exists.
- Easing is Linear, because `Sample` already made the curve smooth (no overshoot).
- Joints that never move get Weight 0, so walking still works.
- `Bake` replaces an older row or sequence with the same name.

Keep two copies of the KeyframeSequence: `ReplicatedStorage/.../StudioPreview` (for testing before upload) and `ServerStorage/.../AnimationSources` (for the owner's upload).

## 6. Playing it in the game

- Config line: `Name = { Id = 0, Length = 1.6, Hits = { 0.55 }, Fallback = "Bite" }`. `Hits` are the contact times for sound and effects.
- While Id is 0: a Studio playtest plays `KeyframeSequenceProvider:RegisterKeyframeSequence(preview)`, and the live game uses the fallback animation.
- Play on the **owner's client** through the character's `Animator`, `Priority = Action`, `Looped = false`, fade 0.15. Roblox replicates it to others.
- Keep tracks in a **strong** table and reset it on `CharacterAdded`. A weak table can lose the track.
- The server decides bites, cooldowns and rewards. The client only shows.
- Animations only work if the game's group owns them or has access.

## 7. Animations already made (reuse first)

| Name | Length | Contact | ID | Use |
|---|---|---|---|---|
| SweetEat | 1.3 | 0.5 | 72217528108372 | one bite, right hand |
| ChipsEat | 1.5 | 0.9 | 124416570556331 | take a piece with the left hand, eat |
| ChipsSnatch | 1.5 | 0.9 | 118450773994492 | eat a snatched or offered piece |
| ChipsReact | 1.0 | none | 72464541168839 | pull the food away |
| FoodLick | 2.4 | 0.42, 1.02, 1.62 | 139278503882953 | 3 licks |
| FoodIceBite | 1.8 | 0.6 | 119090725408135 | cold bite |
| FoodChocoBite | 1.6 | 0.55 | 102613664428598 | bite and snap |
| FoodSqueeze | 1.8 | 0.6 | 129497848925677 | squeeze a sachet, two hands |
| FoodSour | 1.3 | none | 82618807203684 | sour face, head shake |
| FoodPalm | 2.0 | 1.2 | 127671053291867 | pour in the palm, throw in the mouth |
| FoodOffer | 1.2 | none | 86994214944937 | give something to a friend |

## 8. Full working example (FoodChocoBite)

Run in Edit mode (Studio MCP `execute_luau` or the Command Bar). It clones the modules first because `require` caches old code.

```lua
local CH=game:GetService("ChangeHistoryService")
local ST=game.ServerStorage.TeaStallShopSystem
local tmp=ST.AnimationTools:Clone() tmp.Parent=game.ServerStorage
local S=require(tmp.PoseSolver) local PR=require(tmp.PoseRigs)
local rec=CH:TryBeginRecording("FoodChocoBite animation")
local rig=S.NewRig() local J=PR.Joints(rig)
local ga=rig.RightHand.RightGripAttachment.CFrame
local tool=game.ServerStorage.TeaStallShopItems.Sweets["Milk Chocolate"]
local grip=tool.Grip
local hy,hz=rig.Head.Size.Y,rig.Head.Size.Z
local vars={{"RightUpperArm","X",10,140},{"RightUpperArm","Y",-45,45},{"RightUpperArm","Z",-50,45},{"RightLowerArm","X",0,140},{"RightHand","X",-35,35},{"RightHand","Z",-25,25},{"RightHand","Y",-40,60}}
local dir=Vector3.new(0,.6,.8)
local function solve(off,head,start)
 local st=table.clone(start) st.Head=head
 return (S.Solve(J,vars,st,function(p)
  local h=p.RightHand*ga*grip:Inverse()
  local target=p.Head*Vector3.new(0,-.3*hy/1.2-off*.3,-hz/2-off)
  return (h*Vector3.new(0,.42,0)-target).Magnitude^2*20+(1-h.UpVector:Dot(p.Head:VectorToWorldSpace(dir)))*.4+(1-math.abs(h.XVector:Dot(p.Head.XVector)))*.2
 end,5e-6))
end
local g=table.clone(S.Hold) g.RightUpperArm=Vector3.new(50,20,-25) g.RightLowerArm=Vector3.new(95,0,0)
local O=solve(.28,Vector3.new(4,0,0),g)
local B=solve(.02,Vector3.new(-8,0,0),O)
local B2=table.clone(B) B2.Head=Vector3.new(-10,0,-3)
local T=solve(.2,Vector3.new(6,-8,-6),B)            -- snap: head turns away, wrist twists
T.RightHand+=Vector3.new(8,0,-18)
local function mix(a,b,k,head) local r={} for n in {RightUpperArm=1,RightLowerArm=1,RightHand=1} do r[n]=a[n]:Lerp(b[n],k) end r.Head=head return r end
local keys={{0,S.Hold},{.36,O},{.55,B},{.66,B2},{.78,T},{1.0,mix(O,S.Hold,.4,Vector3.new(7,0,-8))},{1.2,mix(O,S.Hold,.5,Vector3.new(3,0,8))},{1.38,mix(O,S.Hold,.6,Vector3.new(5,0,-4))},{1.6,S.Hold}}
local o={}
for n,p in {O=O,B=B,T=T} do local f=S.FK(J,p) local h=f.RightHand*ga*grip:Inverse() table.insert(o,n.." pt "..tostring(f.Head:PointToObjectSpace(h*Vector3.new(0,.42,0))).." dir "..tostring(f.Head:VectorToObjectSpace(h.UpVector)).." UA "..tostring(p.RightUpperArm).." LA "..p.RightLowerArm.X.." H "..tostring(p.RightHand)) end
S.Bake("FoodChocoBite",keys,{0,.09,.18,.27,.36,.43,.49,.55,.61,.66,.72,.78,.85,.93,1.0,1.1,1.2,1.29,1.38,1.49,1.6},{Markers={[.55]="Bite"},At=Vector3.new(30,3,-70),SaveTo="ReplicatedStorage.TeaStallShopSystem.Tools.Food.StudioPreview",
 Prop=function(r) local p=tool.FoodMesh:Clone() p.FoodWeld:Destroy() p.Anchored=true p.CFrame=r.RightHand.CFrame*ga*grip:Inverse() p.Parent=r end})
local as=ST.Tools.Food.AnimationSources
if as:FindFirstChild("FoodChocoBite") then as.FoodChocoBite:Destroy() end
game.ReplicatedStorage.TeaStallShopSystem.Tools.Food.StudioPreview.FoodChocoBite:Clone().Parent=as
rig:Destroy() tmp:Destroy()
if rec then CH:FinishRecording(rec,Enum.FinishRecordingOperation.Commit) end
return table.concat(o,"\n")
```

## 9. PoseSolver (full code)

```lua
-- PoseSolver — Edit-mode helper for PoseRigs (no playtest needed).
-- The rig is the real avatar of the Studio user (same joints as in a playtest, checked 2026-12-02).
-- A pose = { [part name] = Vector3 degrees } -> Transform = CFrame.Angles(x, y, z). Missing joints = rest.
local S = {}
local PoseRigs = require(script.Parent.PoseRigs)

-- hand pose while a tool is held (toolnone), measured live
S.Hold = { RightUpperArm = Vector3.new(79, 0, 0), RightLowerArm = Vector3.new(13, 0, 0), RightHand = Vector3.zero, Head = Vector3.zero }

function S.NewRig()
	local rig = game:GetService("Players"):CreateHumanoidModelFromUserId(game:GetService("StudioService"):GetUserId())
	for _, d in rig:GetDescendants() do
		if d:IsA("LuaSourceContainer") then d:Destroy() end
	end
	return rig
end

local function tf(v) return CFrame.Angles(math.rad(v.X), math.rad(v.Y), math.rad(v.Z)) end

-- part CFrames for a pose; HumanoidRootPart = identity (looks toward -Z)
function S.FK(joints, pose)
	local out = { HumanoidRootPart = CFrame.identity }
	for _, j in joints do
		local v = pose[j.name]
		out[j.name] = out[j.part0.Name] * j.c0 * (v and tf(v) or CFrame.identity) * j.c1:Inverse()
	end
	return out
end

-- vars = { {"RightUpperArm","X",-30,170}, ... }; cost(parts, pose) -> number. Coordinate descent.
function S.Solve(joints, vars, start, cost, penalty)
	local pose = table.clone(start)
	local function total(p)
		local c = cost(S.FK(joints, p), p)
		for _, v in vars do
			local d = ((p[v[1]] or Vector3.zero) - (start[v[1]] or Vector3.zero))[v[2]]
			c += (penalty or 2e-6) * d * d
		end
		return c
	end
	local best = total(pose)
	for _, step in { 32, 16, 8, 4, 2, 1, 0.5 } do
		for _ = 1, 60 do
			local better = false
			for _, v in vars do
				for _, s in { step, -step } do
					local cur = pose[v[1]] or Vector3.zero
					local n = cur[v[2]] + s
					if n >= v[3] and n <= v[4] then
						local p = table.clone(pose)
						p[v[1]] = Vector3.new(v[2] == "X" and n or cur.X, v[2] == "Y" and n or cur.Y, v[2] == "Z" and n or cur.Z)
						local c = total(p)
						if c < best - 1e-9 then best, pose, better = c, p, true end
					end
				end
			end
			if not better then break end
		end
	end
	return pose, best
end

-- smooth curve through key poses (no overshoot): keys = { {t, pose}, ... }
function S.Sample(keys, t)
	local out = {}
	local names = {}
	for _, k in keys do for n in k[2] do names[n] = true end end
	local function val(i, n, a) return (keys[i][2][n] or Vector3.zero)[a] end
	local function slope(i, n, a)
		if i == 1 or i == #keys then return 0 end
		local s0 = (val(i, n, a) - val(i - 1, n, a)) / (keys[i][1] - keys[i - 1][1])
		local s1 = (val(i + 1, n, a) - val(i, n, a)) / (keys[i + 1][1] - keys[i][1])
		if s0 * s1 <= 0 then return 0 end
		return 2 * s0 * s1 / (s0 + s1)
	end
	local i = 1
	while i < #keys - 1 and t > keys[i + 1][1] do i += 1 end
	local h = keys[i + 1][1] - keys[i][1]
	local u = math.clamp((t - keys[i][1]) / h, 0, 1)
	for n in names do
		local r = {}
		for _, a in { "X", "Y", "Z" } do
			local p0, p1, m0, m1 = val(i, n, a), val(i + 1, n, a), slope(i, n, a) * h, slope(i + 1, n, a) * h
			r[a] = (2*u^3 - 3*u^2 + 1) * p0 + (u^3 - 2*u^2 + u) * m0 + (-2*u^3 + 3*u^2) * p1 + (u^3 - u^2) * m1
		end
		out[n] = Vector3.new(r.X, r.Y, r.Z)
	end
	return out
end

-- row of posed rigs in Workspace.AnimationPoses.<name> + KeyframeSequence (saved in saveTo)
-- opt = { Markers = { [frame time] = "Name" }, Prop = function(rig) end, At = Vector3, SaveTo = string }
function S.Bake(name, keys, times, opt)
	local all = workspace:FindFirstChild("AnimationPoses") or Instance.new("Folder")
	all.Name = "AnimationPoses"
	all.Parent = workspace
	local old = all:FindFirstChild(name)
	if old then old:Destroy() end
	local f = Instance.new("Folder")
	f.Name = name
	f:SetAttribute("Priority", "Action")
	f:SetAttribute("Loop", false)
	f:SetAttribute("Easing", "Linear")
	f:SetAttribute("SaveTo", opt.SaveTo)
	local template = S.NewRig()
	for i, t in times do
		local rig = template:Clone()
		local pose = {}
		for n, v in S.Sample(keys, t) do pose[n] = tf(v) end
		rig.Name = string.format("%02d", i)
		rig:SetAttribute("Time", t)
		if opt.Markers and opt.Markers[t] then rig:SetAttribute("Marker", opt.Markers[t]) end
		rig.HumanoidRootPart.CFrame = CFrame.new(opt.At + Vector3.new(4.5 * (i - 1), 0, 0))
		PoseRigs.Apply(rig, pose)
		for _, a in rig:GetChildren() do
			if a:IsA("Accessory") then
				local h = a:FindFirstChild("Handle")
				local w = h and h:FindFirstChildOfClass("Weld")
				if w and w.Part1 then h.CFrame = w.Part1.CFrame * w.C1 * w.C0:Inverse() else a:Destroy() end
			end
		end
		if opt.Prop then opt.Prop(rig) end
		local hum = rig:FindFirstChildOfClass("Humanoid")
		if hum then hum:Destroy() end
		local b = Instance.new("BillboardGui")
		b.Size = UDim2.fromScale(3, 0.8)
		b.StudsOffset = Vector3.new(0, 2.2, 0)
		b.Adornee = rig.Head
		local l = Instance.new("TextLabel")
		l.Size = UDim2.fromScale(1, 1)
		l.BackgroundTransparency = 1
		l.TextScaled = true
		l.TextColor3 = Color3.new(1, 1, 1)
		l.TextStrokeTransparency = 0.3
		l.Text = string.format("%d · %.2fs", i, t)
		l.Parent = b
		b.Parent = rig
		rig.Parent = f
	end
	template:Destroy()
	f.Parent = all
	return PoseRigs.Build(f), f
end

return S
```

## 10. PoseRigs (full code)

```lua
--!strict
--[[
	PoseRigs — turn several posed rigs (one rig = one keyframe) into ONE animation (KeyframeSequence).
	Works in Edit mode, no playtest needed. Supports R15 rigs with Motor6D or the new AnimationConstraint joints.

	How to use (Command Bar or a Studio script):
	  local PoseRigs = require(game.ServerStorage.TeaStallShopSystem.AnimationTools.PoseRigs)
	  local ks = PoseRigs.Build(workspace.AnimationPoses.ColdDrinkGulp)

	The folder:
	  - each child Model = one frame. Attribute  Time (number, seconds)  — required.
	    Optional attribute  Marker (string)  — adds a keyframe marker (e.g. "Gulp") at that time.
	  - folder attributes (optional): Loop (bool), Priority (string, e.g. "Action"),
	    SaveTo (string path, default ServerStorage.TeaStallShopSystem.AnimationOutput), Easing ("Cubic"/"Linear"/"Constant"...)
	  - only joints that moved in at least one frame are animated (Weight 1). Untouched joints get Weight 0,
	    so walking/legs keep playing normally under the animation.

	Posing by hand: rotate a body part with the Rotate tool. Select the part AND every part below it
	(e.g. UpperArm + LowerArm + Hand) so the arm stays connected. The script reads where each part is.
]]

local PoseRigs = {}

export type Joint = { name: string, part0: BasePart, part1: BasePart, c0: CFrame, c1: CFrame }

local EPS = 1e-3

-- every joint of a rig, parents first (root -> torso -> limbs)
function PoseRigs.Joints(rig: Model): { Joint }
	local list: { Joint } = {}
	for _, d in rig:GetDescendants() do
		if d:IsA("Motor6D") and d.Part0 and d.Part1 then
			table.insert(list, { name = d.Part1.Name, part0 = d.Part0, part1 = d.Part1, c0 = d.C0, c1 = d.C1 })
		elseif d:IsA("AnimationConstraint") and d.Attachment0 and d.Attachment1 then
			local a0, a1 = d.Attachment0 :: Attachment, d.Attachment1 :: Attachment
			local p0, p1 = a0.Parent, a1.Parent
			if p0 and p1 and p0:IsA("BasePart") and p1:IsA("BasePart") then
				table.insert(list, { name = p1.Name, part0 = p0, part1 = p1, c0 = a0.CFrame, c1 = a1.CFrame })
			end
		end
	end
	-- sort parents first
	local depth: { [BasePart]: number } = {}
	local byChild: { [BasePart]: Joint } = {}
	for _, j in list do byChild[j.part1] = j end
	local function d(p: BasePart): number
		if depth[p] then return depth[p] end
		local j = byChild[p]
		depth[p] = j and (d(j.part0) + 1) or 0
		return depth[p]
	end
	table.sort(list, function(a, b) return d(a.part1) < d(b.part1) end)
	return list
end

-- read the pose of a rig: joint name -> Transform (same value an animation Pose stores)
function PoseRigs.Read(rig: Model): { [string]: CFrame }
	local out: { [string]: CFrame } = {}
	for _, j in PoseRigs.Joints(rig) do
		out[j.name] = j.c0:Inverse() * j.part0.CFrame:Inverse() * j.part1.CFrame * j.c1
	end
	return out
end

-- put a rig into a pose (joint name -> Transform). Missing joints = identity (rest pose).
function PoseRigs.Apply(rig: Model, pose: { [string]: CFrame })
	for _, d in rig:GetDescendants() do
		if d:IsA("BasePart") then d.Anchored = true end
	end
	for _, j in PoseRigs.Joints(rig) do
		local t = pose[j.name] or CFrame.identity
		j.part1.CFrame = j.part0.CFrame * j.c0 * t * j.c1:Inverse()
	end
end

local function moved(cf: CFrame): boolean
	if cf.Position.Magnitude > EPS then return true end
	local _, angle = cf:ToAxisAngle()
	return math.abs(angle) > EPS
end

function PoseRigs.Build(folder: Instance): KeyframeSequence
	local frames: { { rig: Model, time: number, marker: string? } } = {}
	for _, c in folder:GetChildren() do
		if c:IsA("Model") then
			local t = c:GetAttribute("Time")
			assert(typeof(t) == "number", c:GetFullName() .. " needs a number attribute 'Time'")
			local m = c:GetAttribute("Marker")
			table.insert(frames, { rig = c, time = t, marker = typeof(m) == "string" and m ~= "" and m or nil })
		end
	end
	assert(#frames >= 2, "need at least 2 posed rigs")
	table.sort(frames, function(a, b) return a.time < b.time end)

	local joints = PoseRigs.Joints(frames[1].rig)
	local poses: { { [string]: CFrame } } = {}
	local used: { [string]: boolean } = {}
	for i, f in frames do
		poses[i] = PoseRigs.Read(f.rig)
		for name, cf in poses[i] do
			if moved(cf) then used[name] = true end
		end
	end

	local easingName = folder:GetAttribute("Easing")
	local easing = Enum.PoseEasingStyle.Cubic
	if typeof(easingName) == "string" then
		local ok, e = pcall(function() return (Enum.PoseEasingStyle :: any)[easingName] end)
		if ok and e then easing = e end
	end

	local ks = Instance.new("KeyframeSequence")
	ks.Name = folder.Name
	ks.Loop = folder:GetAttribute("Loop") == true
	local pri = folder:GetAttribute("Priority")
	ks.Priority = (typeof(pri) == "string" and (Enum.AnimationPriority :: any)[pri]) or Enum.AnimationPriority.Action

	for i, f in frames do
		local kf = Instance.new("Keyframe")
		kf.Time = f.time
		local byName: { [string]: Pose } = {}
		-- root pose (the part that is nobody's child, usually HumanoidRootPart)
		local function poseFor(part: BasePart, parentPose: Instance): Pose
			local p = Instance.new("Pose")
			p.Name = part.Name
			p.Weight = used[part.Name] and 1 or 0
			p.CFrame = used[part.Name] and (poses[i][part.Name] or CFrame.identity) or CFrame.identity
			p.EasingStyle = easing
			p.EasingDirection = Enum.PoseEasingDirection.InOut
			p.Parent = parentPose
			byName[part.Name] = p
			return p
		end
		for _, j in joints do
			local parentPose = byName[j.part0.Name]
			if not parentPose then parentPose = poseFor(j.part0, kf) end
			poseFor(j.part1, parentPose)
		end
		if f.marker then
			local m = Instance.new("KeyframeMarker")
			m.Name = f.marker
			kf:AddMarker(m)
		end
		kf.Parent = ks
	end

	-- save
	local ss = game:GetService("ServerStorage")
	local target: Instance = ss
	local saveTo = folder:GetAttribute("SaveTo")
	if typeof(saveTo) == "string" and saveTo ~= "" then
		local node: Instance? = game
		for seg in saveTo:gmatch("[^%.]+") do
			if node and seg ~= "game" then node = (node :: Instance):FindFirstChild(seg) end
		end
		assert(node, "SaveTo path not found: " .. saveTo)
		target = node :: Instance
	else
		local shop = ss:FindFirstChild("TeaStallShopSystem") or ss
		local outF = shop:FindFirstChild("AnimationOutput")
		if not outF then
			outF = Instance.new("Folder")
			outF.Name = "AnimationOutput"
			outF.Parent = shop
		end
		target = outF :: Instance
	end
	local old = target:FindFirstChild(ks.Name)
	if old and old:IsA("KeyframeSequence") then old:Destroy() end
	ks.Parent = target

	local names = {}
	for n in used do table.insert(names, n) end
	print(`[PoseRigs] {ks:GetFullName()}: {#frames} keyframes, length {frames[#frames].time}s, joints: {table.concat(names, ", ")}`)
	return ks
end

return PoseRigs
```

## 11. Common problems

| Problem | Fix |
|---|---|
| Prop misses the mouth in game | Fitted to the wrong rig, or `tool.Grip` changed after solving. Solve again. |
| Arm twists through the body | Better start pose, tighter joint limits. |
| Arm jumps between two frames | Solve the second pose starting from the first one. |
| Both hands hide the prop | Change `tool.Grip` or move the free hand. |
| Last bite is in the air | Adjust how much the food shrinks. |
| Edited module has no effect | `require` cached it. Require a fresh clone. |
| Black or timed-out screenshot | Studio may be minimized. Ask the owner to open it or send a picture. |
| Animation does not play live | Not owned by the game's group. The owner uploads it there. |
