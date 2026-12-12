# WOLFMAN Training Tools V1.0 - Historical Feature Inventory

This is the original V1.0 reference, not a complete dev8 specification. See CHANGELOG.md and README.md for release changes.

This inventory was compiled from the frozen V1.0 source code (`WOLFMAN_PROJECT`, V1.0 payload, 2026-12-07). It is the reference for the video tutorial and the illustrated PDF manual.

**Conventions:**
- Labels are given in English, as the menu shows them.
- The menu also exists in **Darija (Latin script)** and **French**.
- Paths are relative to the game folder `...\THE KING OF FIGHTERS XV\KOFXV\Binaries\Win64`.

---

## 1. Product summary

| Item | Value |
|---|---|
| Name | WOLFMAN Training Tools |
| Version | V1.0 (UE4SS mod version `1.0`) |
| Game | THE KING OF FIGHTERS XV, v2.52, Steam, Windows 64-bit |
| Framework | UE4SS 3.0.1 (C++ mod `WOLFMANTrainingTools` + Lua gate `WolfmanModeDiagnostic`) |
| Developer | WOLFMAN (Mohamed Oubah) |
| Based on | Hitbox Viewer for KOF XV by 473671866 (MIT) |
| Scope | **Offline Training Mode only.** Unofficial tool, not affiliated with SNK. |
| Languages | Darija (Latin), English, French |

### Main modules
1. **Frame Meter:** P1 and P2 timelines, HUD frame advantage, tooltips, Auto Freeze.
2. **Advanced indicators:** invulnerability dots, stun / wake-up details, jump data, gap analysis.
3. **Hitbox Viewer:** 14 box types in 4 groups, per player, with colours, opacity and outline thickness.
4. **Safe Jump analyzer and library.**
5. **Meaty analyzer and library.**
6. **Combo Library, Community Library, Personal Setups (notebook) and Exchange History.**
7. **Save State / Load State:** 8 in-memory slots, configurable hotkeys.
8. **Guide, Settings (language, menu scale, hotkeys, Evidence Collector), About & Credits.**
9. **Diagnostics:** native advantage trace (CSV), Evidence Collector, Save State diagnostics. These are for support and advanced users.

---

## 2. Activation and the Offline Training gate

The tools work **only** while the Lua gate reports `CANDIDATE`. The gate script checks the following every 500 ms and writes the result to `Mods\WOLFMANTrainingTools\Data\training_state.txt`:

| Check | State written when it fails |
|---|---|
| Game subsystem available | `LOCKED|SUBSYSTEM_UNAVAILABLE` |
| Game mode is Training | `LOCKED|NOT_TRAINING` |
| Not online | `LOCKED|ONLINE` |
| Not matchmaking from Training | `LOCKED|MATCHMAKING` |
| Battle object exists | `LOCKED|NO_BATTLE` |
| Battle has begun | `LOCKED|WAITING_BATTLE` |
| Battle not finished | `LOCKED|BATTLE_FINISHED` |
| Round not finished | `LOCKED|ROUND_FINISHED` |
| Both players valid | `LOCKED|PLAYERS_UNAVAILABLE` |
| All of the above pass | `CANDIDATE|P1=<id>|P2=<id>` |

**How the C++ mod uses the gate file:**
- It only trusts the file if it was written within the last **1 second** and its format is valid.
- If the mod folder cannot be located, the gate stays **LOCKED** (fail-closed).
- When the gate closes, or the game window loses focus, the overlay and menu hide immediately.
- In Ranked, Casual, Online Training, matchmaking, character select, menus and between rounds, nothing is shown or read.

**UE4SS tab** (UE4SS GUI console, if the user enables it): it shows the version and attribution, the offline-only notice, the Unreal readiness, the gate state (OFFLINE TRAINING CANDIDATE / locked reason) and the Save State status.

---

## 3. Hotkeys

| Key | Action | Condition |
|---|---|---|
| **F1** | First press starts the live Frame Meter. Later presses show / hide it. | Game window focused, gate open |
| **F2** | Open / close the WOLFMAN menu | Meter started (F1), gate open |
| **F3** | Reset the meter and this session's exchange history | Meter started |
| **F4** | Arm the native advantage trace (diagnostics; records up to 600 samples) | Meter started |
| **F5** | Export the trace to `Data\native_adv_trace.csv` (+ `native_adv_context.txt`) | After F4 |
| **F6** (default) | Save State: Quick Save to the selected slot | Hotkeys enabled, game focused, gate open |
| **F7** (default) | Save State: Quick Load from the selected slot | Same |
| **F8** (default) | Save State: previous slot | Same |
| **F9** (default) | Save State: next slot | Same |

**Save State hotkey rules:**
- They can be rebound on the Save State page. The choices are None, F6–F11, Insert, Delete, Home, End, Page Up, Page Down and Numpad 0–9.
- F1–F5 (WOLFMAN) and F12 (Steam screenshot) cannot be used, and the same key cannot be bound twice.
- They are ignored while a slot name is being typed.

**Mouse (menu open):**
- Left click and the wheel work in the menu.
- Drag the header to move the menu; drag the bottom-right grip to resize it.
- Double-click a slider to restore its default.
- With the menu closed, hovering a filled meter cell shows a tooltip, if Frame tooltips is on.

---

## 4. Menu structure (F2)

The menu is grouped into sections, each with pages:

| Section | Pages |
|---|---|
| METER | Frame Meter, Advanced |
| VISUALIZER | Hitbox Viewer |
| TRAINING | Save State |
| ANALYZERS | Safe Jump, Meaty |
| LIBRARIES | Combo Library, Community Library, Personal Setups, Exchange History |
| HELP | Guide, Settings, About |

The last page opened is remembered (`menu_page`). The menu position, size, scale and language are saved automatically when the menu closes.

### 4.1 Frame Meter page
- **Display:**
  - **Show Frame Meter** (F1);
  - **Auto Freeze:** keeps the last exchange on screen and resumes on new combat. It does not pause the game;
  - **Frame tooltips.**
- **HUD Frame Advantage:**
  - a toggle that draws the advantage numbers over the game's own FRAME (+/-) indicators, both sides;
  - colours: blue = plus, orange = minus, white = 0F;
  - sliders: HUD P1 X, HUD P2 X, HUD Y, HUD text size;
  - **Fit to 16:9 game picture**, which follows a letter- or pillar-boxed picture;
  - **Reset HUD appearance.**
- **Meter appearance:**
  - sliders: Text size, Bar height, Meter width, Vertical position, Background opacity;
  - **Reset appearance.**
- **Preferences:** **Save preferences**; **Reset meter (F3)**.
- **Diagnostics card:**
  - native advantage trace: **Arm trace (F4)** / **Export CSV (F5)**, up to 600 observed samples;
  - "Candidate offsets only; compare against the original FRAME HUD".

### 4.2 Advanced page (Advanced Meter Indicators)
- **Experimental invulnerability dots:**
  - white dot = candidate strike invulnerability;
  - purple dot = throw-avoidance probe;
  - neither means confirmed immunity.
- **Advanced details (stun / wake-up / invulnerability):** extra summary rows above the meter.
- **Jump Data:** Pre / Air / Land / Total for Hop, Hyper Hop, Jump and Super Jump, for each player.
- **Safe Jump Analyzer** and **Meaty Analyzer** toggles: a result line under the meter.
- Note: gap and invulnerability values are experimental observations, not certified engine ticks.

### 4.3 Frame Meter colour legend (Guide page)
- **Cell types:**
  - Startup, Active, Recovery;
  - Hitstun, Blockstun;
  - FreezeCandidate (hitstop), FreeGap;
  - Neutral, PreJump, Airborne, Landing, GuardReady;
  - ThrowSequence, Captured;
  - Knockdown, Ukemi;
  - UnclassifiedAttack, Unknown.
- **Dots:** invulnerability candidate (white) and throw avoidance probe (purple).
- **Readouts:**
  - Startup / Active / Recovery / Total per move;
  - **Advantage:** who regains control first; + means earlier;
  - **Gap:** free frames between blocked attacks. 0F = true blockstring; 1–3F = possible frame trap; the Guide shows a 4F gap example.

### 4.4 Hitbox Viewer page
- **Players:**
  - **Player 1** and **Player 2** switches;
  - **Show all** and **Hide all**;
  - projectile boxes are drawn when either player is enabled.
- **Appearance:**
  - **Hitbox Opacity**, 0–1, default 0.20;
  - **Outline Thickness**, 0.1–10, default 1.0.
- **Box types:** each has an on/off switch and a colour picker.

| Group | Box types |
|---|---|
| OFFENSE | Attack box, Throw box, Projectile, Ground follow-up |
| DEFENSE | Guard box, Invulnerability, Parry, Throw parry, Guard trigger |
| BODY & COLLISION | Pushbox, Hurtbox, Throw hurtbox |
| PROJECTILE INTERACTION | Projectile reflect, Projectile negate |

- **Buttons:** **Save hitbox preferences**, **Reset hitbox defaults**.
- **Hitbox status / diagnostics** (expandable):
  - Show player origin markers;
  - Ignore projection return value (original V0.24 behaviour);
  - Retry projection setup.

### 4.5 Safe Jump page and Meaty page
- **Analyzer toggle:**
  - Safe Jump rates the jump-in after a knockdown;
  - Meaty rates attack timing against the opponent's wake-up;
  - the result appears under the meter.
- **Library for the category:**
  - Embedded original entries, with a character filter;
  - **My setups**: New setup, Edit, Delete, Use estimated P1 advantage;
  - each entry shows Character / Opponent, Commands, Conditions / Position (Midscreen / Corner), Result, Source;
  - **Copy notation** / **Paste**.

### 4.6 Combo Library, Community Library, Personal Setups, Exchange History
- **Combo Library:**
  - embedded community combos;
  - your own combos, stored in the personal notebook.
- **Community Library:**
  - categories: Safe Jump, Meaty, Combo;
  - character filter;
  - each entry shows its conditions, result, status and **source**;
  - **Use in notebook** copies an entry to Personal Setups;
  - embedded data: 10 safe-jump, 3 meaty and 4 combo entries.
- **Personal Setups (notebook):**
  - fields: category, character, opponent, commands, position, advantage (manual, or the estimated P1 advantage), result, notes;
  - Save / Update / Edit / Delete with confirmation;
  - Copy notation and Paste (clipboard); Restore embedded;
  - stored in `Data\wolfman_my_setups.txt`, written atomically;
  - an invalid notebook is never overwritten ("Invalid notebook; original preserved").
- **Exchange History:** the last **12** archived exchanges of the session (0 = newest), with their meter and advantage.

### 4.7 Save State page
- **Save State / Load State card:**
  - status message;
  - Selected slot, **Quick Save** and **Quick Load**;
  - "Offline Training Mode only. Snapshots live in memory for this session only (never written to disk)".
- **Slots (8):** each slot has:
  - a select button with its name, state, capture time, P1/P2 ids and load count;
  - **Save / Overwrite**, **Load**, **Delete**;
  - **Rename** (up to 31 characters).
- **Clear All** empties every slot.
- **Invalidation:** snapshots become invalid after a character, stage or battle change, or after leaving Training.
- **Save State hotkeys card:**
  - **Hotkeys enabled** (only while the game window has focus);
  - key pickers for Quick Save / Quick Load / Previous Slot / Next Slot;
  - **Save preferences.**
- **In-game validation** (advanced):
  - choose one of 18 test scenarios, see per-scenario counters, confirm **Looks correct**;
  - **Stress: 300 Save/Load cycles**, during which the game freezes for about 5 s.
- **Diagnostics** (advanced):
  - resolution, anchor, objects, operations, verified fields, refusals, meter sync, last error;
  - **Round-trip self-test**;
  - **Write report**, which creates `Data\Diagnostics\WOLFMAN_SaveState_Report_<date>.txt`;
  - **Experimental: presentation resync flag**, off by default.
- **Diagnostics V0.72** card:
  - Kept snapshots N / limit, with an orange warning at 75% and red at the limit;
  - **Limit (0 = off)**, 0–256, default 32;
  - load object-reference counters (SAME / DIFF / NULL);
  - **Mark visual glitch**, which writes a MARK line to the session log.
- **Messages** (localized):
  - State Saved Successfully, State Loaded Successfully;
  - Empty Slot, Invalid Snapshot, Training Mode Required, Snapshot No Longer Compatible;
  - Save State Unavailable During Transition, Save State unavailable on this build;
  - Slot deleted, All slots cleared, Request already pending, Operation failed;
  - Round-trip self-test passed / failed;
  - Snapshot memory limit reached - restart the game to reset.

### 4.8 Settings page
- **Language:** Darija (Latin) / English / Français. It applies to the whole menu.
- **Menu scale:**
  - Automatic (follows screen height) or Manual with − / +;
  - each step uses its own crisp font;
  - **Reset menu position and size.**
- **Preferences:** **Save all preferences** saves the meter, HUD, hitboxes, language, menu position, size and scale.
- **Hotkeys:** a reference card.
- **Evidence Collector:**
  - **Automatic collection**, on by default; offline Training only; read-only;
  - status and export.
- **Status:** Overlay, Live meter, Mode ("Offline Training Mode only").

### 4.9 About page
- **Identity:** logo, V1.0 chip, OFFLINE TRAINING ONLY and UNOFFICIAL chips.
- **Version:** software version, build date, target game build, framework, Dear ImGui version.
- **Original work and contributors:**
  - 473671866 (Hitbox Viewer, MIT);
  - LegacyData and LegacyScanner reused unchanged;
  - people thanked by the original author;
  - community library sources.
- **WOLFMAN development:** developer and copyright; list of WOLFMAN features.
- **Licenses:** every component with its copyright and license; **Show MIT License text**.
- **Scope and disclaimer:** offline only; not affiliated with SNK.

---

## 5. Settings file (`Data\overlay_settings.ini`, header `[WOLFMAN_SETTINGS_V1]`)

The file is validated on load: unknown keys, out-of-range values or duplicate keys reject the whole file, and the defaults are used.

| Key | Default | Range | Meaning |
|---|---|---|---|
| language | 1 | 0–2 | 0 Darija, 1 English, 2 French |
| meter | 1 | 0/1 | Frame Meter visible |
| hud | 1 | 0/1 | HUD Frame Advantage |
| tooltips | 1 | 0/1 | Frame tooltips |
| advanced | 0 | 0/1 | Advanced details rows |
| inv_probe | 1 | 0/1 | Invulnerability dots |
| safe_jump / meaty | 1 / 1 | 0/1 | Analyzer result lines |
| hud_p1_x / hud_p2_x / hud_y | .110 / .965 / .255 | see menu | HUD position |
| hud_scale | 1.0 | 0.65–1.8 | HUD text size |
| hud_fit | 1 | 0/1 | Fit to 16:9 picture |
| text_scale | 1.4 | 1.0–1.8 | Meter text size |
| bar_scale | 1.0 | 0.7–1.4 | Bar height |
| width_scale | 0.68 | 0.50–0.85 | Meter width |
| vertical_position | 0.78 | 0.35–0.80 | Meter vertical position |
| meter_opacity | 0.95 | 0.2–1.0 | Background opacity |
| p1_hitboxes / p2_hitboxes | 0 / 0 | 0/1 | Hitbox players |
| hitbox_alpha | 0.2 | 0–1 | Hitbox opacity |
| hitbox_thickness | 1.0 | 0.1–10 | Outline thickness |
| box_0 … box_13 `_enabled`, `_0.._3` | type defaults | 0–1 | Per-type on/off and RGBA colour |
| menu_valid, menu_x/y/w/h, menu_scale, menu_page | auto | — | Menu geometry, scale (0 = auto) and last page |
| evidence_collector | 1 | 0/1 | Evidence Collector |
| ss_hotkeys | 1 | 0/1 | Save State hotkeys enabled |
| ss_key_save / load / prev / next | F6 / F7 / F8 / F9 | key codes | Save State hotkeys |
| ss_slot | 0 | 0–7 | Selected slot |
| timeline_columns | 80 | 80/120/180/240 | Stored only; no menu control in V1.0 |

Settings are saved with **Save preferences** or **Save all preferences**. Menu geometry and language are also saved when the menu closes.

---

## 6. Files written by the mod

All files are written under `Mods\WOLFMANTrainingTools\Data\`. No other folder is written, and there is no network access.

| File | Written by |
|---|---|
| `training_state.txt` | Lua gate, every 500 ms |
| `overlay_settings.ini` | Settings |
| `overlay_status.txt` | Overlay status line |
| `wolfman_my_setups.txt` | Personal Setups notebook |
| `native_adv_trace.csv`, `native_adv_context.txt` | F5 export |
| `Diagnostics\WOLFMAN_Evidence_<date>.txt` | Evidence Collector (automatic, 60–180 s per session, about 100–600 KB) |
| `Diagnostics\WOLFMAN_NativeClock_<id>.txt` | Native clock report when the meter session ends (about 50–600 KB) |
| `Diagnostics\WOLFMAN_SaveState_<date>.txt` | Save State session log |
| `Diagnostics\WOLFMAN_SaveState_Report_<date>.txt` | Write report |
| `WOLFMAN_INSTALL.json` | Installer record |

---

## 7. Usage walkthrough (suggested tutorial order)

1. **Install:** run `Install.bat` with the game closed (see README).
2. **Start the game:** Training Mode (offline), choose characters and wait for the battle to start.
3. **F1:** the Frame Meter appears. Do a move and read Startup / Active / Recovery / Advantage.
4. **F2:** open the menu and tour the sections (§4).
5. **Frame Meter page:** HUD advantage, appearance, Auto Freeze, tooltips.
6. **Advanced page:** invulnerability dots, Jump Data, gap analysis.
7. **Hitbox Viewer:** enable P1/P2, choose box types and colours, set opacity and thickness, save.
8. **Safe Jump and Meaty analyzers:** knockdown, then a jump-in or meaty; read the result line; save it as a setup.
9. **Libraries:** browse the community entries, use one in the notebook, write your own setups, check the history.
10. **Save State:** select a slot, F6 to save, F7 to load; F8 / F9 to change slot; rename and delete slots; rebind keys.
11. **Settings:** language and menu scale; save preferences.
12. **About:** credits and licenses.
13. **Uninstall:** run `Uninstall.bat`. Your data is kept unless you choose otherwise.

---

## 8. Known limitations

1. **Offline Training Mode only.** Everything is disabled online, in Ranked, Casual, Online Training, matchmaking, menus and character select, and between rounds.
2. **Game version:** made for KOF XV **v2.52 (Steam, Win64)**.
   - Other builds may not work; Save State disables itself on an unknown build.
   - A game update can break the tools until a new WOLFMAN release.
3. **UE4SS 3.0.1 is required.** The C++ mod is tied to this UE4SS version. Other UE4SS versions are replaced by the installer, after asking.
4. **Microsoft Visual C++ 2015–2022 x64 runtime is required.** It is not bundled; the installer checks for it.
5. **Measurements are observed samples, not certified engine frames.**
   - Invulnerability dots, gap values and the HUD advantage offsets are experimental.
   - Community entries are not all verified on v2.52.
6. **Save State:**
   - snapshots are kept in memory only, for the current session, with 8 slots;
   - they become invalid after a character, stage or battle change, or after leaving Training;
   - visual effects and sound are not verified to rewind; dev8 supports restoring dummy playback when the saved recording identity still matches;
   - each character or battle change after a save keeps about 0.43 MB of memory until the game is restarted, so the kept-snapshot limit (default 32) refuses new saves into empty slots when it is reached;
   - the kept-snapshot **limit value is not saved between sessions** and returns to 32 on restart;
   - the stress test freezes the game for about 5 s.
7. **Hotkeys work only while the game window has focus.** F1–F5 are fixed; F12 is reserved for Steam.
8. **Projectile boxes:** projectiles have no owner field in the known layout, so their boxes are drawn when either player is enabled.
9. **Overlay:**
   - it is a transparent window over the game picture;
   - it hides when the game loses focus, the gate closes, or the window is smaller than 320×240;
   - exclusive full-screen behaviour should be checked in the video session; borderless or windowed is the tested configuration (to confirm).
10. **Interface text is ASCII.** Character names in the libraries and credits use Latin script.
11. **Disk usage:** the Evidence Collector and native clock write diagnostic reports to `Data\Diagnostics` every Training session. Turn off **Settings > Evidence Collector**, or delete old reports, to save space.
12. **UE4SS hot reload (Ctrl+R):** it is **disabled** in the bundled UE4SS settings (`EnableHotReloadSystem = 0`). If UE4SS 3.0.1 was already installed, the installer keeps your own `UE4SS-settings.ini`. In that case, set `EnableHotReloadSystem = 0` there, because a hot reload restarts all mods mid-game.
13. **Advanced and diagnostic controls** (validation scenarios, stress test, presentation resync flag, hitbox projection options) are support tools, not training features.
14. **No controller input for the menu:** it uses the mouse and keyboard.

---

## 9. Items to confirm in game before recording (not verifiable from source)

- Exact on-screen look of each page, for screenshots.
- Behaviour in exclusive full screen compared with borderless or windowed.
- First-run Lua gate on a clean PC, now that the gate path is found at run time.
- The `Mods\mods.txt` entries on a fresh UE4SS install.
