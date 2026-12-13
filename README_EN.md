<div align="center">

<img src="docs/upstream/images/banner.png" alt="WOLFMAN Training Tools (Chinese Edition)" width="100%">

# WOLFMAN TRAINING TOOLS — Unofficial Chinese Edition

**Advanced Offline Training Mod for THE KING OF FIGHTERS XV · v1.0.1-cn.1**

English | [中文](README.md)

</div>

> [!IMPORTANT]
> This repository is an **unofficial Chinese localization** of [WOLFMAN Training Tools V1.0.1](https://github.com/mfoubah-cmyk/WOLFMAN-Training-Tools/releases/tag/v1.0.1) by [mfoubah-cmyk](https://github.com/mfoubah-cmyk/WOLFMAN-Training-Tools), distributed under the project's **MIT license**. Neither the original project nor this edition is affiliated with SNK. **The original author has not been contacted for prior confirmation yet**; if the author requests changes or removal, this repository will comply. Consider supporting the original author on [ko-fi](https://ko-fi.com/wolfmantrainingtools).

## What is localized

- **Mod UI text**: all F2 menu pages (navigation, page content, buttons, sliders, hint bars, footer) and system messages (650+ strings) translated into Chinese. English and French remain selectable (F2 → Settings → Language).
- **F1 live frame meter**: state names (Startup / Active / Recovery / Hitstun …), the summary line (Startup X / Total Y / Advantage Z), player labels, and Safe Jump / Meaty badges are all in Chinese.
- **Default language**: Chinese on first launch (the Chinese text replaces the Moroccan Darija slot, which is no longer available).
- **User guide**: a 24-page Chinese PDF ships with the release package and is also downloadable separately.
- Terms follow the glossary in [docs/zh-CN/terminology.md](docs/zh-CN/terminology.md). Numeric nomenclature (236P), key names (F1–F9) and community abbreviations are kept as-is.

**Not localized**: the character filter list, third-party license texts and credits, and internal diagnostic logs / CSV column names remain in English.

**Technical note**: the original mod compiles all strings and fonts into `main.dll`. This edition applies a binary patch — Chinese strings live in an appended `.wolfzh` section, pointer slots are redirected, the ImGui glyph ranges are extended with CJK, and the default language is switched to Chinese. The installer's checksum manifest is updated accordingly. Patch tooling and the audit log live in `tools/` (in this repository).

## Install / Uninstall

1. Download `WOLFMAN_Training_Tools_V1.0.1-cn.1.zip` from Releases and extract the whole folder.
2. Run `Install.bat` (requires Steam KOF XV v2.52). The installer verifies package integrity, locates the game directory and backs up existing files.
3. Launch the game, enter **offline Training Mode**, press F2 for the menu.
4. Uninstall with `Uninstall.bat` (personal data is kept).

## Hotkeys

| Key | Function |
|-----|----------|
| F1 | Toggle frame meter |
| F2 | Toggle menu |
| F3 | Reset meter and exchange history |
| F4 / F5 | Arm diagnostic trace / Export CSV |
| F6 / F7 | Quick save / Quick load |
| F8 / F9 | Previous / next save slot |

The full Chinese user guide is inside the release package (`WOLFMAN_Training_Tools_User_Guide_V1.0.1_zh-CN.pdf`).

## Upstream & License

- Upstream: [mfoubah-cmyk/WOLFMAN-Training-Tools](https://github.com/mfoubah-cmyk/WOLFMAN-Training-Tools) (MIT License, Copyright (c) 2026 WOLFMAN / Mohamed Oubah)
- Modifications in this repository are published under **MIT** as well; third-party components are listed in [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt) and [NOTICE.md](NOTICE.md).
- Offline training use only. Use at your own risk.

## Repository layout

| Path | Contents |
|------|----------|
| `game/`, `installer/`, `Install.bat`, `Uninstall.bat` | Text files and installer scripts from the upstream package, kept in their relative layout for verification and provenance |
| `docs/zh-CN/` | Chinese guide sources and translation assets (glossary, menu reference) |
| `docs/upstream/` | Banner and screenshots from the upstream README; the English PDF is kept locally only, not tracked |
| `tools/` | Binary patch, independent verification and packaging scripts |
| `release/` | Local build output (ignored) |

## Version

- `v1.0.1-cn.1` (tracks upstream V1.0.1). SHA-256 checksums are published alongside each Release as `SHA256.txt`; in-package integrity is verified automatically by `Install.bat`.
