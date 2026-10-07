# VEIL

> *Two worlds. One path.*

**VEIL** is a fast-paced 2D dimension-shifting platformer built in Godot 4.3 for Android and Desktop.

---

## 🎮 Game Overview

The core mechanic revolves around seamlessly shifting between two versions of reality:
- **REAL**: The ancient, sunlit natural realm of overgrown ruins, mossy masonry, and stone sentinels.
- **VEIL**: The corrupted astral realm of glowing violet fissures, obsidian monoliths, ethereal wisps, and floating energy bridges.

Platforms, hazards, enemies, and pathways exist conditionally across dimensions. Mastering the game requires switching dimensions mid-jump to land on newly materialized platforms and bypass lethal obstacles.

---

## 🕹 Controls

### Touch / Mobile Controls (HUD)
- **Bottom Left [ ◀ ] [ ▶ ]**: Move Left / Right
- **Bottom Right [ JUMP ]**: Jump (Variable height, Coyote Time, Jump Buffering)
- **Bottom Right [ ATTACK ]**: Slash with Rift Blade
- **Bottom Right [ VEIL ]**: Toggle Dimension (REAL ⟷ VEIL)
- **Top Right [ ⏸ ]**: Pause Menu

### Keyboard Controls (Desktop / Development)
- `A` / `D` or `Left` / `Right` Arrow: Move Left / Right
- `Space` / `W` / `Up Arrow`: Jump
- `J` / `X`: Attack / Slash
- `E` / `K` / `Z` / `Shift`: Dimension Switch
- `Escape` / `P`: Pause
- `R`: Quick Restart Level

---

## 🗺 Levels & Boss

1. **Level 01 — Awakening**: Introduces core platforming, jumps, variable jump heights, and enemy combat.
2. **Level 02 — The Veil**: Introduces the dimension-switching mechanic; cross chasms via Veil bridges.
3. **Level 03 — Fracture**: Moving platforms and alternating dimension spikes/hazards.
4. **Level 04 — Echoes**: Fast-paced parkour gauntlet featuring dimension-bound Stalkers, Wisps, and Guardians.
5. **Level 05 — The Warden**: 3-Phase multi-dimension boss fight against the ancient titan who wields both realms.

---

## 🛠 Project Structure

```text
VEIL/
├── project.godot
├── export_presets.cfg
├── build_apk.sh
├── README.md
│
├── assets/
│   ├── characters/       # Player spritesheet (idle, run, jump, attack, hurt, death)
│   ├── enemies/          # Stalker, Wisp, Guardian spritesheets
│   ├── bosses/           # Warden boss spritesheet
│   ├── environments/     # Real & Veil tiles, parallax backgrounds, props
│   ├── ui/               # Touch HUD buttons, bars, 9-patch frames
│   └── audio/            # 12 synthesized SFX WAVs + 4 looping BGM tracks
│
├── scenes/
│   ├── player/           # player.tscn
│   ├── enemies/          # stalker.tscn, wisp.tscn, guardian.tscn
│   ├── bosses/           # warden.tscn
│   ├── objects/          # checkpoint, hazard_spikes, moving_platform, portal_goal
│   ├── ui/               # touch_controls, hud, pause_menu, settings_menu, main_menu
│   └── levels/           # level_01.tscn .. level_05.tscn
│
├── scripts/
│   ├── autoload/         # game_manager.gd, dimension_manager.gd, audio_manager.gd, save_manager.gd
│   ├── entities/         # player.gd, stalker.gd, wisp.gd, guardian.gd, warden_boss.gd
│   ├── objects/          # dimension_object.gd, checkpoint.gd, hazard.gd, moving_platform.gd, portal_goal.gd
│   ├── ui/               # hud.gd, touch_controls.gd, main_menu.gd, pause_menu.gd, settings_menu.gd
│   ├── levels/           # level_base.gd
│   └── camera_controller.gd
│
└── build/
    └── VEIL-release.apk  # Signed Android APK ready for install
```

---

## 📦 How to Build the Android APK

Ensure Godot 4.3+, Android SDK (API 34), and JDK 17 are installed:

```bash
cd /home/ferrianes/Code/VEIL
./build_apk.sh
```

The APK will be generated at `/home/ferrianes/Code/VEIL/build/VEIL-release.apk`.

---

## 🧪 Running QA Tests

Run the automated test suite headless:

```bash
godot --headless --path /home/ferrianes/Code/VEIL res://tests/qa_test.tscn
```
