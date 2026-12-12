## PLAYER USER GUIDE

Built by a competitive player, for competitive players.

![img](images/4454ba293f4837d3f75c808ddd0fd92b4eda6dda556578654f09502c04f839eb.jpg)

Actual KOF XV gameplay with the synchronized Frame Meter. Private Beta footage.

V1.0.1-dev8

KOF XV 2.52

OFFLINE ONLY

Windows x64 / Steam | English edition | December 2026

PRIVATE BETA • UNOFFICIAL TOOL • DO NOT REDISTRIBUTE THE BETA PACKAGE

## WOLFMAN / TRAINING TOOLS

## 01 / START HERE

## Your training manual

A practical reference for installation, daily lab work and advanced training analysis.

Choose your route

03 Install & first launch

04 Hotkeys & F2 navigation

05 Frame Meter: read an exchange

06 Complete colour legend

07 Frame Advantage

08 Gap Detection & Frame Traps

09 Knockdown & movement

10 Hitbox Viewer: controls

11 All 14 collision box types

12 Safe Jump Analyzer

13 Meaty Analyzer

14 Save State / Load State

15 Dummy Recording Playback

16 Libraries & personal setups

17 Customize the interface

18 Diagnostics & troubleshooting

19 Uninstall, limits & credits

## READ THIS FIRST

All measurements are observed samples, not certified simulation ticks. The beta is intended for offline Training Mode only. Treat experimental results as evidence to test, not a substitute for matchup practice.

## 02 / QUICK START

# Install the Private Beta

Use the original complete player ZIP; no source code or development tools are needed.

## Requirements

KOF XV v2.52 on Steam, Windows 64-bit, and Microsoft Visual C++ 2015–2022 x64 Runtime. UE4SS 3.0.1 is bundled. The installer rejects unsupported game builds.

01 Close KOF XV — Exit the game completely. Keep the original ZIP and your existing mod backups.

02 Extract the entire ZIP — Use Extract All; keep game, installer, licenses, and SHA256SUMS.txt together.

03 Run Install.bat — Double-click the installer. It verifies package hashes, checks the game build and locates Steam automatically.

04 Select the game folder if asked — Steam > Library > KOF XV > Manage > Browse local files. Supply the game root or its KOFXV\Binaries\Win64 folder.

05 Review the UE4SS prompt — If an incompatible loader is present, the installer asks before replacing it. Existing replaced files are backed up.

06 Launch and activate — Start offline Training, choose characters and wait for the battle. Press F1 to start the meter; F2 opens the menu.

EXPECTED INSTALLER MESSAGE

WOLFMAN Training Tools V1.0.1-dev8 installed and verified. If verification fails, stop and re-extract the complete package. Do not bypass the build check.

## KEEP YOUR ORIGINAL FILES

Replacement backups: Win64\WOLFMAN_Backups\<date>. Keep this folder until you have successfully uninstalled or restored the original files.

Missing runtime? Microsoft Visual C++ x64 runtime download.

## 03 / CONTROLS

## Your control centre

F1 starts the live meter. F2 gives access to every training tool.

![img](images/40424ec918a49c9348c9fd0c0aab2c73ff8eba8e747e9e1f1141518f86c3f983.jpg)

Actual F2 interface: the left navigation separates analysis, training, libraries and support.

| Action | Key |
|--------|-----|
| Start / show / hide Frame Meter | F1 |
| Open / close menu after the meter starts | F2 |
| Reset meter and current exchange history | F3 |
| Arm diagnostics trace / export CSV | F4 / F5 |
| Quick Save / Quick Load (default) | F6 / F7 |
| Previous / next Save State slot (default) | F8 / F9 |

The game window must have focus and the offline gate must be open. Use the mouse wheel to scroll the menu, drag its header to move it, and drag its lower-right corner to resize. Double-click a slider to restore its default.

## 04 / FRAME ANALYSIS

## Read every frame

Two synchronized rows show how both players progress through an exchange.

![](images/b2a3f0466aa06be44cc31520a0888291ba3ace83823677b36322fbf3d2e64419.jpg)

Real whiff example: Geese, 7F Startup / 34F Total; no contact advantage is displayed.

![img](images/7af5238ba4b6a0f9b3f021eacbdd14f102c575a59f79b51f8c3bd5b04366c387.jpg)

Detail of the original meter. The number labels represent contiguous coloured segments.

| Readout | How to interpret it |
|---------|---------------------|
| Startup | Time until an attack becomes active. The reported startup includes the first active frame. |
| Active | Period in which the attack can connect. |
| Recovery | Time before the attacker can act again. |
| Total | Reported duration of the move. |
| Advantage | Difference in the observed return to control between the two players. |

### LAB DRILL

Press F3 to reset, stand outside attack range, perform one normal, then inspect the cells and totals. Enable Frame tooltips to hover over an individual sample. Auto Freeze holds the exchange without pausing the game.

## 04 / FRAME ANALYSIS

## The colour language

Exact colour swatches taken from the dev8 Frame Meter implementation. Hex values are extracted from the original PDF vector data.

### Core combat states

| Swatch | State | Hex | Description |
|--------|-------|-----|-------------|
| <span style="display:inline-block;width:14px;height:14px;background:#03B393;border-radius:3px;vertical-align:middle"></span> | Startup | `#03B393` | Attack preparation. |
| <span style="display:inline-block;width:14px;height:14px;background:#CF2D6E;border-radius:3px;vertical-align:middle"></span> | Active | `#CF2D6E` | Attack can connect. |
| <span style="display:inline-block;width:14px;height:14px;background:#0772BC;border-radius:3px;vertical-align:middle"></span> | Recovery | `#0772BC` | Attacker returning to neutral. |
| <span style="display:inline-block;width:14px;height:14px;background:#4FF8F8;border-radius:3px;vertical-align:middle"></span> | Freeze candidate | `#4FF8F8` | Observed stop flag; potential hitstop. |
| <span style="display:inline-block;width:14px;height:14px;background:#FBFB3F;border-radius:3px;vertical-align:middle"></span> | Hitstun | `#FBFB3F` | Defender in hit reaction. |
| <span style="display:inline-block;width:14px;height:14px;background:#EFAA2F;border-radius:3px;vertical-align:middle"></span> | Blockstun | `#EFAA2F` | Defender locked in guard reaction. |
| <span style="display:inline-block;width:14px;height:14px;background:#3B4B5B;border-radius:3px;vertical-align:middle"></span> | Free gap | `#3B4B5B` | Observed free frames between attacks. |
| <span style="display:inline-block;width:14px;height:14px;background:#13314B;border-radius:3px;vertical-align:middle"></span> | Neutral | `#13314B` | No classified action or reaction. |

### Movement, throws & other states

| Swatch | State | Hex | Description |
|--------|-------|-----|-------------|
| <span style="display:inline-block;width:14px;height:14px;background:#64C3F4;border-radius:3px;vertical-align:middle"></span> | Pre-jump | `#64C3F4` | Jump preparation. |
| <span style="display:inline-block;width:14px;height:14px;background:#7C54DB;border-radius:3px;vertical-align:middle"></span> | Airborne | `#7C54DB` | Airborne movement. |
| <span style="display:inline-block;width:14px;height:14px;background:#BD824B;border-radius:3px;vertical-align:middle"></span> | Landing | `#BD824B` | Landing phase. |
| <span style="display:inline-block;width:14px;height:14px;background:#7C9A7C;border-radius:3px;vertical-align:middle"></span> | Guard ready | `#7C9A7C` | Observed guard-ready state. |
| <span style="display:inline-block;width:14px;height:14px;background:#904BAF;border-radius:3px;vertical-align:middle"></span> | Throw sequence | `#904BAF` | Throw action. |
| <span style="display:inline-block;width:14px;height:14px;background:#B87CD1;border-radius:3px;vertical-align:middle"></span> | Captured | `#B87CD1` | Captured defender state. |
| <span style="display:inline-block;width:14px;height:14px;background:#7C5E36;border-radius:3px;vertical-align:middle"></span> | Knockdown | `#7C5E36` | Downed / wake-up sequence. |
| <span style="display:inline-block;width:14px;height:14px;background:#1D9ABD;border-radius:3px;vertical-align:middle"></span> | Ukemi | `#1D9ABD` | Recovery / tech state. |
| <span style="display:inline-block;width:14px;height:14px;background:#696E82;border-radius:3px;vertical-align:middle"></span> | Unclassified attack | `#696E82` | Attack phase not classified. |
| <span style="display:inline-block;width:14px;height:14px;background:#646464;border-radius:3px;vertical-align:middle"></span> | Unknown | `#646464` | Insufficient classification. |

## DOTS ARE EXPERIMENTAL

White = candidate strike invulnerability; purple = throw-avoidance probe. Neither proves immunity. Enable in Advanced and verify using real attacks.

## Frame Advantage

Know who regains control first after contact.

![](images/ca9319b80ebd8da9265671558528cca26b90e5ed14159313b28b2475ba70548d.jpg)

Negative: P1 -15F; P2 +15F.

![](images/30e58081c4a4669f1d079d3bb2a19c339924801ba49fb32acf0c5ac4578944f7.jpg)

Positive: P1 +2F; P2 -2F.

![](images/b0fe97e73908eb9b79217d60e59bc943baf157bd040b16b0c78e5c00fdea42a8.jpg)

Actual -15F meter readout.

![](images/4191e9bca839f782fe8ef5ea6315b512cbd0bc68c442fc570991311704ef4c8a.jpg)

Actual +2F meter readout.

### NEGATIVE / -F

The defender can act first. A move is punishable only if the opponent has an appropriate attack that reaches in time, accounting for range and the situation.

### POSITIVE / +F

The attacker can act first. For example, +2F gives an observed two-frame head start; the next move still depends on startup and distance.

### 0F & WHIFF

0F means both players regain control together in the measured exchange. No contact advantage is expected on a pure whiff; a dash is not a zero result.

### Try it in training

Set the dummy to Guard All. Compare one negative and one positive attack. Match the tool’s readout against KOF XV’s native FRAME HUD. The meter uses red for negative, blue for positive; the optional HUD overlay uses orange for negative and blue for positive.

05 / PRESSURE

# Gap Detection & Frame Traps

Use openings between blocked attacks to evaluate pressure.

![](images/ddb771571a65fb5b19df35f45d649c5a7c236442de5bf1aec03b1b5cf6eb0d1e.jpg)

Showcase V3 still: highlighted observed gap during a blocked pressure sequence.

## What the gap means

A gap is the observed interval in which the defender is no longer in blockstun before the next attack connects. A 0F gap would mean no observed opening; the beta did not display the 0F indicator in the recorded test.

ILLUSTRATIVE TIMELINE / NOT GAME DATA

![Illustrative timeline: guard reaction, free gap, opportunity to act](images/1797059958823.png)

Orange = guard reaction; slate gap = opportunity to act. Example illustrates a gap, not a guaranteed frame trap.

01 Test a blocked string — Turn Guard All on and execute the same two attacks at consistent spacing.

02 Test the response — Record a fast defensive button and replay it in the opening. A frame trap catches that attempted action with the next hit.

03 Confirm the outcome — Try other startup speeds, invincible reversals, rolls and spacing. A gap does not by itself prove a frame trap.

### BETA LIMIT

The gap is experimental. No dedicated frame-trap verdict or visible 0F marker is promised by this guide; confirm the actual counter-hit outcome in the game.

# Knockdown and jumps

Build repeatable wake-up setups and compare movement timing.

![img](images/05e4311f60cb0dcdd21106c3b1beddee245672507f2fa868e6b01b9fa8a21cc8.jpg)

Showcase V3 still: KD Advantage readout after a knockdown.

**Knockdown Advantage**: compare the attacker’s return to control against the opponent’s observed wake-up readiness. Use a sweep or another knockdown, wait for wake-up, then read KD Advantage. Recheck after ukemi, corner changes and different knockdowns.

![](images/ee170782e43e1e4ab85d4c641cdbcca449f9684492068bdfa893fa9fe778a6e5.jpg)

Showcase V3 still: movement analyzer displays Pre / Air / Land / Total.

F2 > Advanced > Jump Data: enable the display and choose the player(s) if needed. Test Hop, Hyper Hop, Jump and Super Jump separately. Pre is preparation, Air is airborne time, Land is landing recovery, Total is the observed full duration.

### PRACTICAL USE

Compare jump durations, then use knockdown advantage to build safe-jump or meaty timing. Repeat against the same wake-up conditions; numbers remain observations.

## 06 / VISUALIZER

# Hitbox Viewer

See the collision geometry behind the animation.

![img](images/fad82889c44137e975a61d5e3597d6d8693e75add91cd2b564143b6bb8254f78.jpg)

Actual Hitbox Viewer settings: individual toggles and colour swatches. Scroll for the remaining groups.

![](images/44377f21b27e803f53ae201874c0de14c5ae749a55408ba5305f91f4148d2931.jpg)

Showcase V3 still: red attack box illustrates the active attack area.

01 **Choose players** — F2 > Hitbox Viewer. Enable Player 1 and/or Player 2. Enable both to study attack and defense interaction.

02 **Choose box types** — Start with Attack box, Hurtbox and Pushbox; then enable Throw box or Projectile for specific tests.

03 **Adjust and save** — Set opacity and outline thickness for readability. Click Save hitbox preferences. Use Reset hitbox defaults to restore the preset.

## All collision box types

Four groups, 14 switches. Each type can be given its own display colour.

| Box type | Purpose |
|----------|---------|
| Attack box | Region of an attack that can connect. |
| Throw box | Throw interaction region. |
| Projectile | Projectile interaction area. |
| Ground follow-up | Region for supported grounded follow-ups. |
| Guard box | Guard-related collision region. |
| Invulnerability | Invulnerability-related geometry; not a guarantee of immunity. |
| Parry | Parry-related region. |
| Throw parry | Throw-parry related region. |
| Guard trigger | Guard-trigger interaction region. |
| Pushbox | Body collision / spacing region. |
| Hurtbox | Vulnerable region that an attack can contact. |
| Throw hurtbox | Region relevant to being thrown. |
| Projectile reflect | Reflection interaction region. |
| Projectile negate | Negation interaction region. |

### RECOMMENDED LAB VIEW

Enable both players; show only Attack box, Hurtbox and Pushbox first. Test a move at maximum range. Add projectile or throw boxes when you need to investigate those interactions.

Hurtbox, pushbox and other box types are documented in the package. Clear standalone gameplay images of these types were not available in the supplied footage. The list describes their purpose rather than inventing visual proof.

## 07 / ANALYZERS

# Safe Jump Analyzer

Test whether your jump-in can land in time to guard a wake-up reversal.

![](images/0dce61cc6a881c3f46f50e680c7f09b9c862411375a03b90a0645b5edf0c6c60.jpg)
SAFE JUMP verdict after the tested reversal.

![](images/eea94aec2cb5af8265664fbdf21a73ad9315e094f27fddcb953bc888174da5cd.jpg)

UNSAFE JUMP: the reversal catches the attacker.

01 Enable the analyzer — F2 > Safe Jump, or F2 > Advanced > Safe Jump Analyzer. Keep the Frame Meter visible and choose the relevant player.

02 Set up a knockdown — Choose a repeatable knockdown and jump-in. Record or configure the dummy to perform a reversal on wake-up.

03 Execute and defend — Perform the jump attack, then attempt to guard the reversal on landing. Read the verdict panel above the meter.

04 Repeat the matchup test — Vary reversal speed, character, position and wake-up behavior. Record successful setups in the Safe Jump library or Personal Setups.

SAFE JUMP - XF

A green verdict reports a tested blocked reversal and the observed reversal startup where available. It does not certify safety against all reversals.

UNSAFE JUMP

A red verdict indicates the observed reversal hit the jumper. Adjust jump timing and re-test. No displayed verdict is not proof of safety.

The analyzer recognizes supported jump / attack states; pending, no-contact or inconclusive attempts may not produce a final displayed result.

07 / ANALYZERS

## Meaty Analyzer

Time your attack to meet the opponent’s first observed wake-up opportunity.

![](images/9537eaaaf52918250e0fd1b090e8b6364d3011f4ab7322b1971f2affaac31ef9.jpg)

PERFECT MEATY: green result in the original overlay.

![](images/befccc7d48378a3ad2a7609c071875ce76e9b0abbbf6d16ee77da5e9227823f0.jpg)

EARLY -7F: red result from the recorded attempt.

01 Enable Meaty — F2 > Meaty or Advanced > Meaty Analyzer. Choose the relevant player and turn off Safe Jump if you want a clean readout.

02 Create a consistent knockdown — Use the same knockdown, distance and wake-up behavior for each attempt.

03 Time the follow-up — Attack during wake-up. Read the result and adjust the delay before your next attempt.

04 Save the setup — Record character, commands, position, outcome and the conditions under which the timing worked.

| Verdict | Interpretation |
|---------|----------------|
| PERFECT MEATY | Contact matches the observed wake-up timing. |
| EARLY - XF | The attack ended too early relative to wake-up. Delay the follow-up. |
| LATE - XF | Contact occurred late relative to wake-up. Start sooner. |

### NO VERDICT?

A whiff, incomplete sequence or unrecognized state may not yield a visible verdict. Repeat from a fresh knockdown. The verdict uses observed samples rather than certified simulation frames.

## 08 / TRAINING

# Save State / Load State

Recreate a supported training situation without manually resetting each attempt.

![](images/aac58e34bc4e3296bb5b08cc90ac57c2d6abaf819c0bea4fe715d7e163d47ba2.jpg)

Save State segment from Showcase V3.

![](images/0b6fc3bc569f52b60a2bea9ace1fb85d939ce0d4abdc8df607b3f43ac1f630ab.jpg)
Load State segment from Showcase V3.

## Quick workflow

01 Select a slot — F2 > Save State. Choose one of eight slots. F8 and F9 cycle slots by default.

02 Save the current state — Press F6 or Quick Save. Watch for the save confirmation. Use the slot name to identify the setup.

03 Practice the sequence — Attempt a combo, punish, defensive response or wake-up setup.

04 Restore the situation — Press F7 or Quick Load. Verify the restored positions and relevant state before repeating.

| Control | Action |
|---------|--------|
| Slot controls | Save / Overwrite, Load, Delete, Rename (up to 31 characters). |
| Clear All | Delete all in-memory snapshots. |
| Hotkeys | Enable or rebind Quick Save, Quick Load, Previous Slot and Next Slot; Save preferences. |

### SESSION ONLY

Eight snapshots live in memory, not on disk. Character, stage or battle changes, or leaving Training, invalidate them. Audio and visual effects are not guaranteed to rewind.

## Dummy Playback restore

Resume the supported saved recording position, not just the fighters’ positions.

![img](images/e42bf66acad5454621e826af1719152be8974286d66024886c7b544453106a8d.jpg)

Showcase V3 still: recorded dummy playback restoration demonstration.

01 Record the dummy — Use KOF XV’s Training Recording controls to record a fixed sequence of inputs.

02 Start playback — Play the recording and let the dummy begin the sequence.

03 Save during playback — Use Quick Save at a recognizable point mid-sequence.

04 Let it continue — Allow the recording to advance beyond the saved point.

05 Load and compare — Quick Load. Check that playback resumes from the saved point rather than simply restarting.

### DEV8 BEHAVIOUR

Dummy Playback restoration is enabled by default and can be disabled under Save State > Dummy Playback. The saved recording identity must still match. Do not edit or replace the recording between save and load.

This feature was combined with Save/Load in the supplied showcase recording. A separate screenshot of the Save State settings card was not available; the workflow above follows the package README and changelog.

## 09 / LIBRARIES

## Build your own notebook

Store repeatable lab knowledge and review past exchanges.

Showcase V3 still: Combo Library with notation and visual command icons.

| Page | Purpose |
|------|---------|
| Safe Jump / Meaty | Filter embedded setups by character; create, edit or delete your own entries; copy notation or paste. |
| Combo Library | Browse embedded community combos or record your own in the notebook. |
| Community Library | Filter Safe Jump, Meaty or Combo. Review conditions, result, status and source; Use in notebook copies an entry. |
| Personal Setups | Record category, character, opponent, notation, position, advantage, result and notes. Save / Update / Edit / Delete. |
| Exchange History | Review the last 12 archived exchanges from the session; newest is 0. F3 resets current history. |

### EXAMPLE NOTEBOOK ENTRY

Category: Safe Jump • Character: your fighter • Opponent: tested matchup • Position: Corner • Commands: exact tested sequence • Result: blocked wake-up reversal • Notes: reversal tested, timing, spacing. Never mark an untested setup as verified.

## 10 / CUSTOMIZATION

## Make it yours

The Black & Gold interface is adjustable without changing the mod files.

![img](images/dd24e8839a0ed77fbad17db8806b712d63f7ddd8ad7c7dd13364959cdd1d7dd5.jpg)

Showcase V3 still: the actual Frame Meter appearance sliders.

| Area | Options |
|------|---------|
| Frame Meter | Show Frame Meter, Auto Freeze, Frame tooltips; Text size, Bar height, Meter width, Vertical position, Background opacity; reset appearance. |
| HUD Advantage | Toggle both HUD values; adjust P1/P2 X, Y, text size; Fit to 16:9 game picture; reset HUD appearance. |
| Verdict panel | Adjust Safe Jump / Meaty text size and horizontal / vertical position. |
| Hitbox Viewer | Per-player visibility, per-type colours, opacity (default 0.20), outline thickness (default 1.0). |
| Settings | English / Français / Darija (Latin); automatic or manual menu scale; reset menu position and size; Save all preferences. |

### SAVE PREFERENCES

Use Save preferences / Save all preferences. Menu position, size, scale and language are also saved when the menu closes. Double-click sliders to reset them.

## 11 / SUPPORT

## Troubleshooting & evidence

Start with safe, reversible checks. Do not bypass the offline gate.

| Symptom | What to check |
|---------|---------------|
| F1 / F2 not working | Enter offline Training and start the battle. Focus KOF XV. Press F1 before F2. Use windowed or borderless if needed. |
| Installer refuses | Check full extraction, SHA-256, KOF XV v2.52 Steam build and Visual C++ x64 runtime. Close the game. |
| Overlay disappears | The overlay hides when focus is lost or the training gate closes. Avoid online matchmaking; restart offline Training. |
| Wrong result / no verdict | Reset with F3, reproduce one action, compare native HUD, report exact character, move and conditions. |
| Save State fails | Use a compatible slot in the same battle; avoid transitions. Check whether the memory limit or recording change invalidated the state. |
| OBS overlay missing | Use Display Capture on the dedicated game screen, hide cursor; Game Capture did not show this overlay in the recorded test. |
| Exit crash | An isolated non-reproduced exit crash was reported. Save logs, game/build details and reproduction steps. |

## Collect a useful report

Use F4 to arm a trace (up to 600 samples) and F5 to export native_adv_trace.csv and native_adv_context.txt. Settings > Evidence Collector can export or disable automatic collection. Save State > Diagnostics can write a report; do not run stress tests during normal practice.

### DATA FOLDER

Win64\Mods\WOLFMANTrainingTools\Data\

Contains settings, notebook, training_state.txt and Diagnostics. Back up your notebook before reinstalling. Remove old diagnostic reports if disk usage grows.

If any tool appears outside offline Training Mode, exit immediately and report the unexpected gate behavior.


## 12 / RELEASE NOTES

## Uninstall, limits & credits

Keep the beta safe, compatible and properly attributed.

### Uninstall or restore

Close KOF XV and run Uninstall.bat from the original player package. It removes the WOLFMAN mod and restores the previous loader when the installer installed/replaced it. User settings and personal setups are preserved in Win64\WOLFMAN_UserData_<date>. Retain installer backups.

### Private Beta limitations

KOF XV 2.52 Steam only; UE4SS 3.0.1 required. Offline Training only, never Ranked, Casual, Online Training or matchmaking. Observed samples and experimental indicators may be inaccurate. Save State snapshots are session-only; visual/audio rewind is not verified. The kept-snapshot limit defaults to 32 and can require a restart. The bundled UE4SS hot reload is disabled; keep it disabled. No controller menu support. The clean install succeeded on the creator’s PC, but final cross-PC validation is pending.

### Credits & licenses

WOLFMAN Training Tools © 2026 WOLFMAN (Mohamed Oubah), MIT. Based on the KOF XV Hitbox Viewer © 2024 473671866 (MIT). Uses UE4SS, Dear ImGui, PolyHook 2.0, Font Awesome Free, IconFontCppHeaders and Alibaba PuHuiTi. Refer to the original LICENSE.txt, THIRD_PARTY_NOTICES.txt and licenses folder in the distribution.

THE KING OF FIGHTERS and related names/assets belong to SNK CORPORATION. This unofficial tool is not affiliated with, endorsed by, or sponsored by SNK.

### SUPPORT THE PROJECT

Support is optional; the planned community release is free. ko-fi.com/wolfmantrainingtools The Private Beta is for private testing only. Do not redistribute it.

## Documentation basis

Player package README.md, docs/FEATURE_INVENTORY.md, docs/CHANGELOG.md, docs/RELEASE_INFO.md, installer scripts and third-party notices; dev8 backup FrameMeter source; supplied gameplay capture and Showcase V3 stills. Older inventory details were reconciled with dev8 changes. No independent Windows runtime testing was performed for this guide.
