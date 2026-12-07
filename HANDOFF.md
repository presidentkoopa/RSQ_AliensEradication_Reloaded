# HANDOFF: RSQ Aliens Eradication VR Weapons

Current state only. History is in `git log` and, for removed docs, `ATTIC.md`.

## What this repo is

- The pack itself: the repo root (minus `docs/`, `tools/`, `pk3/`) zipped is `pk3/AliensVR_Weapons.pk3`
  (`python3 tools/mkpk3.py . pk3/AliensVR_Weapons.pk3`). On 2026-12-07 the committed pk3 matched every game file
  at `2c15b2f` byte for byte.
- Stock QuestZDoom 17.3 (`9afc750`, GZDoom 4.14.3). No engine changes. ZScript, DECORATE, MODELDEF, ACS, data.
- Load order: `_A01_ALIENS_ERADICATION_TC_2_0.pk3`, `_A02_ERADICATION_MAPSET_2_0.wad`, this pk3. It replaces
  Ermac's `_A03_AliensEradication_VR_addon_v1.0.pk3`; never load both.

## State

| Area | State | Evidence |
|---|---|---|
| Hands on 16 weapon classes, trigger finger, recoil-follow | built | rig render of a fire frame (`hands.zs` header) |
| Hand fits: pistols, shotguns, pulse rifles, flamers | fitted from the RS_ModelSwapper cards, owner approved the sheets 2026-11-08 | `docs/renders/fit/<class>.cards.png`; no rig run, no headset |
| Smartgun hands (rows 8, 16) | placed by hand from the owner's screenshot | `tools/fit_smartgun.py`; written, not rig-verified |
| Magazine reload, 6 handle guns (4 pistols, 2 rifles) | 8/8 phases, refill from reserve | `tools/rtest/suite.py`, Linux rig 2026-10-31 |
| Magazine reload, smartgun | DROP→EMPTY→CARRY→INSERT→DONE, SmartLoaded 0→150 | harness run, 2026-10-24 |
| Magazine reload, flamers | wired (RSR index 4, 10) | no harness run |
| Shotgun: shells by hand, pump by hand | 8 shells, AliensShell 50→42 | `tools/rtest/pump_test.zs`, Linux rig 2026-10-31 |
| Launcher pump (M41A) | built: 20 rounds → 1 grenade | no harness run |
| Pulse rifle LED counter | **broken**: layer 2130 is also the launcher pump's | `docs/BUG_2026-11-09_pulse_counter_layer_clash.md` |
| Power Loader | every feature run on the ModelSwapper rig, 0 script errors / VM aborts | `tools/rig/aerig_run.py`, run `loader_batch4` (2026-11-08) |
| Knife and fist by motion | built | no harness script; never run |
| Smartgun lock-on, gimbal, selector | built | gimbal yaw sign unknown (`ae_gimbal_flip`) |
| Dual wield, holsters, flick reload | built; holsters off by default | not run on the rig |

Nothing has been felt in a headset. Netplay has not been run.

## Next, in order

1. **Fix the pulse rifle counter.** Move `RSQ_Layers.COUNTER` (`zscript/rsq/hands.zs:237`) off 2130 to 2110 (free;
   outside the `vreload` 2102-2104 and `rsr_pump` 2120-2123 loops). Correct the layer list at `zscript/ae/loader.zs:45`.
   Prove it on the rig: the readout counts down from 95 and jumps back on a seated magazine. Full write-up in the
   BUG doc; delete the BUG doc in the same commit.
2. **Headset pass** (owner's eyes; nothing else settles these):
   - `ae_loader_debug 1`: the two claw sparks must sit in the drawn jaws (`ae_loader_claw_scale` if not).
   - Cab: 1.8 m high, 0.25 m back, roof grate a head above the eyes (three sliders, Power Loader page).
   - Left boom on the right? Then `Scale 1 1 1` on the `RSQ_Hands` `loader_arm_l` block (`modeldef.loader.txt`).
   - Smartgun: does the gun lean toward targets? If away, `ae_gimbal_flip 1`. Hands on the right vertical bar and
     the left handlebar.
   - The 2026-11-08 hand fits, the knife stab/slash, the fist punch, the per-arm rumble and footstep rumble.
3. **Launcher pump with the support hand.** Owner: "ideally we can pump the secondary fire". The support hand is on
   the launcher's action and the card has its 14.2 cm stroke; same shape as the shotgun pump.
4. **Satchel grip**: its cross-section (`docs/renders/fit/xsec_ship_Satcheler_3D.png`) shows the plate near the
   fingers, not clasped. A judgement, not a score.
5. Not built, from `docs/PLAN_2026-10-23_owner_all_of_it.md`: the Doom patch (guns on ordinary Doom maps), a
   motion tracker held in the free hand (today the radar is drawn only by the flat HUD: `SOURCE.acs`,
   `sbarinfo.txt`), the belt (`docs/STUDY_2026-10-23_body_gear_on_qzd173.md`). That plan says the smartgun display
   and visor art were unused; both are drawn now (`modeldef.smartgun.txt`, `sbarinfo.txt`).
6. Loader wish list, costed: `docs/REVIEW_2026-11-08_power_loader.md` §3. Owner's call which, if any.

## Standing rulings (owner)

- No engine changes. The Quest runs the stock QuestZDoom app. (2026-10-23)
- Hands: never re-fit a hand the owner has signed off; mark every hand edit in the file; verify by rendering on
  the real engine. (2026-10-23)
- `handtable.zs` comes from `tools/fit_hands_cards.py --write` (pistols, shotguns, rifles, flamers) and
  `tools/fit_smartgun.py` (smartgun rows). Never hand-edit the table. Knife, satchel and smartgun rows were left
  out of the card fit; the smartgun is done by hand, last. (2026-11-08)
- Hand placement is hook + slider, added (`hands.zs`). Baking a slider into a hook means also zeroing the slider:
  `ae_hands_reset` (KEYCONF) does all 24.
- Holsters off by default. (2026-10-22)
- Launcher: 1 pump = 20 rounds from the magazine = 1 grenade. Keep `pumpgl.zs`; do not port BD22's `rsr_m203.zs`
  (a sliding breech for a loose round; the M41A has a pump). (2026-10-22, 2026-10-23)
- Loader: swing 100 damage, knocks aside, stuns. One crush press kills up to an imp; bigger things take a longer
  hold. Knife = 1.3× the fist. (2026-10-31)
- Loader: autonomy to tighten within what the engine teardown allows (2026-11-08). Legs and a body frame for the
  loader were cut (design §2.6, §3.7). The arc's spark look and arc CombatFX are deferred.
- Options page laid out like BD22 VR Weapons: one page, spacers, per-feature submenus at the bottom, no help text.
  (2026-10-31)
- Dual key bound out of the box to the off controller's X. (2026-10-22)
- Multiplayer is out of scope for now. The family rule still holds: play code must not desync.
- Nothing from `_old/` or `RS_HardPoints/`. Nothing pulled in from another package at load time (copies only, e.g.
  the casings from RS_Ballistics).

## Traps (paid for once)

- `out Vector3` is a JIT abort (`Unknown REGT value passed to EmitPARAM`), not a compile error. Write to members.
- ZScript names are case-blind: `claw`/`Claw()`, `look`/`Look()`, `pull`/`Pull()`, `held`, `punch`/`Punch()`,
  `cab[]`/`Cab()`, `N`/`n` (the pose ring was `% 0` for player 0 until renamed `RING`).
- No `.z` off a parenthesised expression. `String.Format("%s", aSpriteID)` aborts the VM and compiles clean.
- A sprite frame exists only if a state names it; a `FrameIndex` for an unnamed frame never draws.
- MODELDEF does not inherit to subclasses; a block naming an unknown class is not a parse error.
- The TC replaces stock monsters and barrels with spawners: spawn `XenomorphAT` with `NO_REPLACE`.
- In VR `A_FireProjectile`'s y/z offsets are discarded (`use_action_spawn_yzoffset` off); `muzzle.zs` moves
  rounds to the measured bore instead. Do not turn the cvar on.
- `A_SetSpeed` from a weapon state does nothing (MovePlayer reassigns Speed); the loader slows you through
  `GetSpeedFactor` on a token.
- A psprite layer in VR rides a controller. Anything body-anchored (the cab) must be a world actor.
- Do not add an `rsr_assist.zs` Mag row on index 1; do not write `vr_two_handed_weapons`; do not use
  `ModifyBobPivotLayer3D`; keep the shotgun's `RSP_Guns.Depth` at 6.00.
- Harness: a reused config lies (the engine writes cvars back on quit). `run.py` copies `template.ini` fresh; the
  ModelSwapper rig ignores `-config`, so `aerig_run.py` restores its ini from git. The pump driver only presses the
  grip: run it with `rsr_grab_with 1`.
- Open the render sheets before trusting a number: the enclosure check measured the wrong thing three times.

## Rig facts

- Rig buttons (QuestZDoom `vr_secondary_button_mappings`): right trigger = attack; right grip + right trigger =
  alt attack; left trigger = off attack; right grip + left trigger = off alt attack; left grip alone = speed.
- Unchased: a held TC alien may not read as `InStateSequence(Pain)` (its Pain may chain); a green counter box sits
  in view through the loader on every frame (the smartgun's layer or the TC HUD).

## Where things are

- `tools/rtest/`: behaviour harness (`suite.py`, `run.py`, `loader_test.zs`). `tools/rig/`: ModelSwapper rig runs.
- `tools/check.sh`: pack + load with the TC, `-norun` (Windows paths in it).
- `docs/`: design, review, audit and study docs, cited by code; `docs/renders/`: the fit sheets.
- `SMARTGUN.md`: the M56's three behaviours. `tools/readme_art/`: the README's art.
