<h1 align="center"><img src="docs/img/title.gif" alt="Aliens VR"></h1>

<p align="center"><b>Aliens: Eradication in VR. Your hands on every gun, every magazine by hand, and a Power Loader you wear.</b><br>
<sub>RS Aliens VR Weapons (Quest) · <code>pk3/AliensVR_Weapons.pk3</code> · QuestZDoom 17.3 · rig-tested, not headset-confirmed yet</sub></p>

Project conceptualized, directed and coordinated by **PresidentKoopa**. All coding done by agentic **Claude**.

A VR weapon pack for Kontra Kommando and Payload4367's **Aliens: Eradication 2.0** total conversion, on stock
**QuestZDoom 17.3**. It starts from Ermac's Aliens Eradication VR addon (his 3D guns and VR hands) and adds the rest:
hand-loaded magazines and shells, a pump you work for the pulse rifle's grenades, two guns at once, a Smartgun that
swings on its harness toward what it has locked, a knife that cuts where your hand goes, and a P-5000 Power Loader
whose arms are your arms. Damage, ammo and sounds stay the TC's own. No engine changes: everything is ZScript,
DECORATE, MODELDEF, ACS and data.

<p align="center"><img src="docs/img/arsenal.png" alt="The arsenal: pistol, pulse rifle, shotgun, smartgun, flamethrower, knife, satchel charge and the Power Loader" width="100%"></p>

<p align="center"><sub>Every weapon family, drawn side-on from its own mesh at its Ready frame (<code>tools/readme_art/</code>).
The Merc, Synth and Yutani guns are reskins of these. Not a game screenshot.</sub></p>

**[Install](#install)** · **[The guns](#the-guns)** · **[Reloading](#reloading)** · **[Two guns](#two-guns)** ·
**[The Smartgun](#smartgun)** · **[Power Loader](#loader)** · **[Knife and fist](#melee)** · **[Shooting](#shooting)** ·
**[Options](#options)** · **[Under the hood](#under-the-hood)** · **[Status](#status)** · **[Credits](#credits)**

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="install"></a><img src="docs/img/h2_install.gif" alt="Install">

On Doom II, load in this order:

```
_A01_ALIENS_ERADICATION_TC_2_0.pk3  ->  _A02_ERADICATION_MAPSET_2_0.wad  ->  pk3/AliensVR_Weapons.pk3
```

- This pack **replaces** `_A03_AliensEradication_VR_addon_v1.0.pk3`: it is that addon with the VR work merged in.
  Do not load both.
- Options: **Options → Aliens VR Weapons**. The Dual key: **Customize Controls → Aliens VR Weapons** (bound to the
  off controller's **X** out of the box).
- **Build it yourself:** `python3 tools/mkpk3.py . pk3/AliensVR_Weapons.pk3` zips the repo root (it leaves out
  `docs/`, `tools/` and `pk3/`).

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="the-guns"></a><img src="docs/img/h2_the-guns.gif" alt="The guns">

**Seven slots, sixteen weapons, a hand on every one.** Each TC weapon is replaced by its `_3D` twin
(`actors/weapons/`, slots in `keyconf.txt`); the Yutani guns are the TC's Yutani versions of the same meshes.

| Slot | Weapons | Alt fire (the TC's own) |
|---|---|---|
| 1 | Power Loader, Combat Knife (marine and Yutani) | see [Power Loader](#loader) |
| 2 | M4A3, Merc, Synth and Yutani pistols | rapid fire (Synth, Yutani) |
| 3 | M37A2 shotgun (marine and Yutani) | burst, or slug with **Shotgun Slugshot Alt Fire** |
| 4 | M41A pulse rifle (marine and Yutani) | the underbarrel grenade |
| 5 | M240 flamethrower (marine and Yutani) | throw the fuel tank |
| 6 | M56 Smartgun (marine and Yutani) | lock-on or free fire |
| 7 | Satchel charge (marine and Yutani) | place it instead of throwing it |

- **Hands on all 16 weapon classes**, and a trigger finger that pulls on the 12 guns. The hands ride the gun's own
  recoil: they follow the mesh's fire kick, pump stroke and reload swing frame by frame (`zscript/rsq/gunmoves.zs`,
  generated from the meshes).
- **Fitted from measured grips.** Pistols, shotguns, pulse rifles and flamers are placed from measured grip lines
  (`tools/fit_hands_cards.py`). The Smartgun's main fist is on the vertical bar behind the drum, the support fist on
  the left handlebar (`tools/fit_smartgun.py`).
- **Left-handed** puts the gun on the left controller and the free hand on the right.
- **Body holsters** (off by default): seven slots, seven places on your body. Each shows the gun's own pickup model.
  Put your off hand within 18 cm of one and that gun comes up. A reload in progress blocks it.

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="reloading"></a><img src="docs/img/h2_reloading.gif" alt="Reloading">

Each gun loads the way it looks like it should.

| How | Guns |
|---|---|
| **Magazine, then rack the slide or pull the handle** | the four pistols, both pulse rifles |
| **Drum or tank, no handle** | both Smartguns, both flamethrowers |
| **Shells one at a time into the port, pump by hand** | both shotguns |

**A magazine reload:**

1. **Drop it.** Press Reload (or flick the gun down). The gun's own magazine falls out as the gun's own mesh.
2. **Take a new one.** Squeeze the off-hand trigger away from the gun. Its rounds come from your reserve.
3. **Seat it.** Bring it to the magazine well. Inside the capture zone it snaps onto the well's axis, and you push it
   home along it.
4. **Rack it.** If the gun was shot dry, grab the slide or charging handle and pull it back.

**And:**

- **The shotgun** takes its shells one at a time: take one, put it to the loading port, push it in along the port.
  You can top it up any time, no Reload needed. After each shot, put your off hand on the pump and work it; the spent
  shell comes out at the back of the stroke. Hand off the pump, the gun pumps itself.
- **The pulse rifle's launcher** is loaded by its pump. Take the pump with the off trigger (within 14 cm), pull it
  back its full 15.9 cm stroke and forward again: 20 rounds from the magazine become one grenade. Alt fire shoots it.
- **Flick down to reload:** snap the barrel 45° down within 4 tics, ending at least 40° below level. It reads the
  barrel's angle, not hand speed, so walking, falling and lifts can't set it off, and it only fires from the ready
  pose, never mid-shot.
- **Grab Ammo With** picks the input: off-hand trigger (default), off-hand grip, or the Use key (held for the
  reload, so it doesn't open the door behind you too).
- **Reload Assist** (0.5 to 3) widens or narrows every capture zone at once. **Show the capture zones** draws them.
- **Don't want it?** Set **Reloading** to **Stock** and Reload runs the TC's own canned reload.

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="two-guns"></a><img src="docs/img/h2_two-guns.gif" alt="Two guns">

- **Pistols, shotguns, pulse rifles and flamethrowers** can go two at a time. Each family has its own switch on the
  **Dual Options** page; all four are off by default.
- **The Dual key** (off controller X) puts the copy in your off hand or gives your hand back. Your hand back is how
  you do a hands-on reload while dual wielding.
- **Each hand has its own magazine**; both draw from one reserve. With both hands full there's no hand to pull a
  magazine with, so each gun reloads with Reload or a flick of that hand.
- **Pistol Start → Start with dual pistols** gives you the second M4A3 from the first tic.

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="smartgun"></a><img src="docs/img/h2_smartgun.gif" alt="The Smartgun">

The M56 does what it does in the film. The full write-up is [SMARTGUN.md](SMARTGUN.md).

- **The lock-on works again.** The TC's Smartgun jumped straight to `LockedOn` with an unconditional `A_Jump(256)`,
  so it never looked for a target. With **Target Lock On** (on) it fires only while it has one in sight, as its
  labels were written to.
- **The harness gimbal.** The gun swings up to 22° left and right and 16° up and down toward the nearest live
  monster within 35° of its muzzle and 2,048 units, in line of sight. Your hands stay put on the bars; only the gun
  swivels. It stands down during a reload and lets go at once on a weapon switch.
- **Rounds that track the lock.** The TC's rounds already seek. Each round's target is set to the gun's lock before it
  moves, so the gun and its rounds agree.
- **A fire selector on the receiver.** Reach up with the off hand and flick the switch (a real surface on the mesh)
  to change between lock-on and free fire. The gun's screen shows which.
- **Gimbal Leans the Wrong Way:** the yaw sign couldn't be checked without a headset. If the gun swings away from
  targets, turn this on.

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="loader"></a><img src="docs/img/h2_loader.gif" alt="Power Loader">

<p align="center"><img src="docs/img/loader.png" alt="The P-5000 Power Loader: its cage and both arms, drawn from the pack's own meshes" width="100%"></p>

Wear it and your arms are its arms: the right boom on the right controller, the left on the left. It is heavy. You
walk at **0.35** speed, every step shakes the floor and rumbles the controllers left, right, left.

| Arm | Input | What it does |
|---|---|---|
| Either | swing it into something | **100 damage**, knocks it aside and stuns it for 35 tics |
| Main | trigger | close the claw: grab a monster or object and carry it |
| Main | trigger, held | **crush**: one squeeze kills anything up to an imp; bigger things take an imp's worth per squeeze, one every 12 tics |
| Main | alt fire (grip + trigger), holding something | **throw** it down the line of the arm; it hurts what it hits, harder the faster it flew |
| Main | alt fire, empty claw | **ram**: 60 damage and a hard shove |
| Off | trigger | **electric arc**: 26 a strike, jumping to 3 bodies |
| Off | alt fire (right grip + left trigger) | **welding torch**: the TC's own fire |

- **Claws where the jaws are.** The grab point is measured from the arm mesh: 1.52 m ahead of your hand and 1.1 m
  out to the side, where the drawn jaws are. **Claw Where Jaws Are Drawn** off puts it back to 72 units straight
  ahead.
- **What you hold stays solid.** A held alien freezes in its pain frame and still stops bullets: a shield, or
  something to ram with. A wall stops what you carry. Nothing hits through walls: swing, ram, arc and crush all check.
- **The cab is in the world.** The cage over your head and the orange beacon on its roof stand at your body, floor
  anchored, 1.8 m up and 0.25 m behind you. It turns with your body, never with a glance; a snap turn carries it.
  The cage takes 35% of every hit.
- **Hit feel.** What you hit freezes for a few tics (hitstop). The controller of the arm that hit rumbles. Sounds
  come from the claw, not from inside your chest.
- **Swings are real swings.** Arm motion is read in your body's own frame, so turning or snap-turning is never a
  swing. A swing must be fast, travel 24 cm in 3 tics, and not be rising.
- **The TC's own attacks are off.** A trigger press used to be the TC's 500-damage punch on top of the claw.

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="melee"></a><img src="docs/img/h2_melee.gif" alt="Knife and fist">

- **The knife cuts where your hand goes.** A thrust along the blade stabs; a fast move across it slashes (a slash
  needs 1.35× the speed). The hand must move 2 m/s and really travel 9 cm, not twitch. The blade's reach is its own
  measured length, 35.5 cm.
- **Swept, not spawned.** The blade is tested along the whole path it moved since last tic, so a fast stab can't skip
  over a body. One swing can open two monsters, neither twice.
- **Knife power** is 1.3× the fist. **Knife Trigger Swing Animation** (off) brings back the TC's own trigger swing.
- **Punch with your free off hand.** A punch counts only when it is fast, mostly forward of your body, a real 12 cm
  jab, and ends 25 cm in front of you. Walking and turning never throw one.

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="shooting"></a><img src="docs/img/h2_shooting.gif" alt="Shooting">

- **Rounds leave the barrel.** In VR the engine throws away every gun's spawn height, so bullets left from the
  controller itself. Each bullet is moved to its gun's measured bore (the pulse rifle's 10 mm barrel is 4.3 cm below
  the controller; the shotgun's 3.4 cm above). Flames and grenades are left alone.
- **Ballistics: Enhanced** (on): chips and dust that match the surface, and a short trail on your projectiles. Hard
  caps keep it cheap on the Quest.
- **Spent casings** (on): one case per shot, from each gun's measured ejection port; one hull per shotgun blast.
- **The pulse rifle's LED counter** on the receiver is meant to show the rounds left. It is broken right now (see
  [Status](#status)).

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="options"></a><img src="docs/img/h2_options.gif" alt="Options">

**Options → Aliens VR Weapons**, one page laid out like BD22 VR Weapons, with the per-feature pages at the bottom:

- **Main page:** VR Hands, Left Handed, Reloading (VR / Stock), Grab Ammo With, Reload Assist, Flick Down to Reload,
  Shotgun Slugshot Alt Fire, Hand Fire Selector, Launcher Pump (rounds per grenade, grab radius), Body Holsters,
  Ballistics, Spent Casings, Rounds Leave the Barrel; then VR Melee, Knife Trigger Swing Animation, Melee Swing Speed,
  Melee Reach, Knife Power, Hitstop.
- **Smartgun Options:** Target Lock On, Harness Gimbal, Gimbal Leans the Wrong Way.
- **Dual Options:** Pistol Start, and a switch each for pistols, shotgun, pulse rifle, flamethrower.
- **Power Loader Options:** walk speed, gravity, the cab (cage, absorb, height, back, turn rate), the claw (where the
  jaws are, reach scale), swing damage / knockback / stun, crush time, throw speed and lift, ram, arc (damage, chain,
  rate, reach, jump), torch, floor shake, hum, clunk, rumble, beacon.
- **Hands: tuning:** forward / up / side sliders for each hand and the support hands, satchel and held-shell rotation.
  `ae_hands_reset` in the console zeroes all 24 hand sliders.
- **Reload: tuning and debug:** Show the capture zones, Print each reload step.

Defaults: on, except Left Handed, Body Holsters, the four dual switches, Shotgun Slugshot, Knife Trigger Swing,
Gimbal Leans the Wrong Way, the debug switches, and the Loader's hum (0 until the pack has a hum loop).

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="under-the-hood"></a><img src="docs/img/h2_under-the-hood.gif" alt="Under the hood">

No engine changes. The TC's weapons are DECORATE, so each `_3D` gun replaces its TC parent and the VR work hangs off
event handlers (`mapinfo.txt`) and a few named states per gun. **About 10,000 lines of ZScript:**

| File | Lines | What it does |
|---|---|---|
| `zscript/ae/loader.zs` | 1,825 | The Power Loader: weight, claws, grab / carry / crush / throw / ram, arc, torch, the cab, hit feel |
| `zscript/rsr/vreload.zs`, `rsr_guns.zs`, `rsr_assist.zs` | 2,226 | The magazine reload (ported from BD22 VR-Reloaded 1.92), per-gun geometry, capture zones |
| `zscript/rsr/rsr_pump.zs`, `rsr_pump_guns.zs` | 1,628 | Shells by hand and the hand-worked pump (from 1.92) |
| `zscript/rsq/hands.zs`, `handtable.zs`, `gunmoves.zs`, `counter.zs` | 1,329 | The hands: which controller draws what, the fits, riding the recoil, the LED counter |
| `zscript/rsq/ballistics.zs`, `casings.zs`, `muzzle.zs` | 913 | Impacts, brass, rounds from the bore |
| `zscript/rsq/melee.zs` | 386 | Knife and fist by motion |
| `zscript/rsq/smartgun.zs`, `switch.zs` | 388 | Gimbal, lock, tracking, the fire selector |
| `zscript/rsq/dual.zs`, `holster.zs`, `flick.zs`, `pumpgl.zs` (+ tables) | 861 | Two guns, holsters, flick reload, the launcher pump |
| `zscript/rsvr/pose.zs` and friends | 403 | Hand history in the body's frame (the "spine" every swing reads) |

- `DECORATE.aedual` / `MODELDEF.aedual`: the off-hand gun copies, generated by `tools/gen_aedual_*.py`.
- **`tools/rtest/`**: the behaviour harness. Real playsim, fake VR hands, scripted input. `suite.py` reloads every
  handle gun; `loader_test.zs` holds the Loader scripts (`aet_loader 1` to `9`). Linux: `AET_ENG`, `AET_TC`,
  `AET_IWAD` (and optional `AET_MAPSET`). See its [README](tools/rtest/README.md).
- **`tools/rig/`**: the Loader batch on the ModelSwapper rig (real QuestZDoom 17.3, OpenXR path, posed controllers).
- **`tools/`** also has the hand fitters, the claw rig, the mesh measurers and `check.sh` (load check with the TC).
- **`docs/`**: the Loader's design and review, the audit, the body-gear study, the fit sheets in `docs/renders/`.
  The current state is [HANDOFF.md](HANDOFF.md).

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="status"></a><img src="docs/img/h2_status.gif" alt="Status">

**Run in the real playsim** with fake VR hands on TC 2.0, 0 script errors or VM aborts:

- on the Linux QuestZDoom 17.3 rig (`tools/rtest/suite.py`, 2026-10-31): all six handle guns reload 8/8 and refill
  from the reserve; the shotgun takes 8 shells one at a time
- in the harness (2026-10-24): the Smartgun's drum reload, start to finish
- on the ModelSwapper rig (`tools/rig/`, 2026-11-08), the Loader: grab, hold and crush; crush a bigger alien in imp-sized bites; swing (100 damage, knocked aside,
  stunned); throw a barrel; ram (60 + a shove); the arc chaining between two aliens; the torch; the cage taking its
  share; the cab turning with a snap turn

**Not felt in a headset yet.** Nothing in this pack has been. Never run on the rig either: the knife and fist
damage, the rumble and footsteps, the Smartgun gimbal, dual wield, holsters and the flamethrower reload.

**Open:**

- **The pulse rifle's LED counter is dark.** It shares psprite layer 2130 with the launcher pump, which draws over
  it every tic. The fix is a one-number move; see
  [docs/BUG_2026-11-09_pulse_counter_layer_clash.md](docs/BUG_2026-11-09_pulse_counter_layer_clash.md).
- Working the launcher pump with the support hand, and the satchel's grip.
- The tuning numbers are first guesses on sliders; none has been set in play.

The ordered list is in [HANDOFF.md](HANDOFF.md).

<p align="center"><img src="docs/img/divider.png" alt=""></p>

<a name="credits"></a><img src="docs/img/h2_credits.gif" alt="Credits">

- **Aliens: Eradication:** Kontra Kommando and Payload4367.
- **Aliens Eradication VR addon, 3D models and VR hands:** Ermac ([iAmErmac](https://github.com/iAmErmac)). Hands
  from his Rusted Legacy work, MIT ([models/rsq/LICENSE_RustedLegacy_MIT.txt](models/rsq/LICENSE_RustedLegacy_MIT.txt)).
- **Models:** M4A3 pistol, M37A2 shotgun and Power Loader from Aliens: Colonial Marines; M260B flamethrower and M56B
  Smartgun from Aliens vs. Predator; M41A pulse rifle, combat knife and satchel charge from Sketchfab and GameBanana.
  All as edited by Ermac; full list in [CREDITS.txt](CREDITS.txt).
- **Effects:** Sgt Mark IV (Brutal Doom), Apeirogon (weather), Cherno (SimSun shader), Tim Barton (skybox).
- **Casing meshes:** RS_Ballistics. **Reload and pump code:** ported from BD22 VR-Reloaded 1.92 and the Quest Weapons
  Kit.
- **QuestZDoom:** Team Beef.
- **Code** (ZScript, MODELDEF, tools): written by Claude for Radiant Silvergun (PresidentKoopa).
