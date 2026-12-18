<div align="center">

<img src="assets/prs-banner.jpg" alt="Birds of a Feather - Paul's Flight Theme for Omarchy 4.6+ Banner" width="100%" />

# Birds of a Feather - Paul's Flight for Omarchy

**A Bloodwood Crimson & Flamed Amber Gold luthiery theme — a tribute to PRS Guitars — for Omarchy 4.6+, Arch Linux & Hyprland**

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-d9a43b?style=for-the-badge&labelColor=120b0c)](https://omarchy.org/)
[![Arch Linux](https://img.shields.io/badge/Arch%20Linux-blue?style=for-the-badge&logo=archlinux&logoColor=d9a43b&color=331619&labelColor=120b0c)](https://archlinux.org/)
[![Hyprland](https://img.shields.io/badge/Hyprland-Wayland-f0be59?style=for-the-badge&labelColor=120b0c)](https://hyprland.org/)
[![Strata](https://img.shields.io/badge/Strata%20%26%20Flea-Quattro%20Sync-a8242c?style=for-the-badge&labelColor=120b0c)](#what-is-themed)
[![License: MIT](https://img.shields.io/badge/Config%20License-MIT-8c1d24?style=for-the-badge&labelColor=120b0c)](LICENSE)

<br />

### Quick One-Line Install (Omarchy 4.6+)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-birds-of-a-feather
```

</div>

---

## Overview

**Birds of a Feather - Paul's Flight** (`birds-of-a-feather`) brings the luthiery craftsmanship, figured flame maple, rosewood fretboards, and iconic bird inlays of **PRS Guitars** to **Omarchy 4.6+**. Every color in [`colors.toml`](colors.toml) is validated to WCAG AA/AAA contrast standards via `omarchy agent look theme`—anchoring the desktop in **Deep Ebony Rosewood** (`#120b0c`), **Aged Mahogany** (`#1d1113`), **Binding Cream** (`#ebe2d8`), **Pearl Inlay White** (`#f7f1e8`), **Flamed Amber Gold** (`#d9a43b`), **Bright Honey Amber** (`#f0be59`), **Bloodwood Crimson** (`#a8242c`), **Burst Wine** (`#331619`), **Abalone Sage** (`#5e7d5a`), and **Charcoal Burst Blue** (`#4f728f`).

Built natively on Omarchy 4.6's `colors.toml` template engine—shipping **zero `.lua` or terminal config overrides**—so both `omarchy-theme-install` and `./install.sh` apply cleanly without dropped files.

### What Is Themed

- **Omarchy 4.6 Native Palette ([`colors.toml`](colors.toml)):** Drives Hyprland `45deg` active border gradients (`Flamed Amber Gold → Bloodwood Crimson → Binding Cream`), inactive borders, **Ghostty**, **Alacritty**, **Foot**, **Kitty**, **Neovim**, **Helix**, **VS Code**, **Qt**, **Obsidian**, **fcitx5**, and RGB keyboard backlighting directly via Omarchy's template engine.
- **Omarchy 4.6 Shell & Waybar ([`shell.toml`](shell.toml), [`waybar.css`](waybar.css)):** Skins the top bar, app launcher, Omarchy menu, notifications, OSD, polkit dialogs, background picker, and lockscreen with Deep Ebony Rosewood & Aged Mahogany surfaces, Burst Wine selections, and Flamed Amber Gold focus rings.
- **System Monitors, Browsers & Icons ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`icons.theme`](icons.theme)):** Dedicated Bloodwood & Flamed Amber graphs for `btop`, matching Chromium/Helium browser chrome (`18,11,12`), and `Yaru-yellow` icon tinting.
- **GTK 3 & GTK 4 ([`gtk.css`](gtk.css) + sync hook):** Cohesive Deep Ebony Rosewood views, Aged Mahogany cards, Burst Wine selections, and Flamed Amber accents across GTK 3 & GTK 4 apps.
- **File Managers (Strata & Flea):** Live **Omarchy Quattro** theme sync out of the box for both **Strata** and **Flea**, plus a standalone [`strata.toml`](strata.toml) custom palette for Strata's theme library.
- **21 High-DPI Master Wallpapers (`2880x1800` WebP, 0% Distortion):** 15 alternating Offset Luthiery plates (`prs_01`–`prs_15`) + 6 full-width centered Showcase variants (`prs_16`–`prs_21`), plus [`scripts/adapt-wallpapers.sh`](scripts/adapt-wallpapers.sh) for seamless `#120b0c` edge extension on 16:9, 21:9, and 32:9 external monitors.
- **Custom Cursor Pack ([`cursors/PRS-Amber-Flight/`](cursors/PRS-Amber-Flight/)):** Dual multi-size XCursor (`24`, `32`, `48` px, 94 aliases) + native SVG Hyprcursor (`24` `.hlc` archives) featuring guitar-pick / angular bird-wing pointers and an **8-frame rotating golden bird-flight / headstock-tuner ring** spinner.
- **Fastfetch Layout ([`fastfetch/`](fastfetch/)):** Custom minimal geometric PRS crest & fretboard ASCII emblem (`fastfetch/prs-birds.txt`) and themed [`fastfetch/config.jsonc`](fastfetch/config.jsonc).
- **2 Lockscreen Explorer QML Presets ([`lock-designs/PRSShowcase.qml`](lock-designs/PRSShowcase.qml) & [`lock-designs/PRSFlight.qml`](lock-designs/PRSFlight.qml)):** Centered crimson-and-ivory showcase clock and asymmetric side-aligned clock with fretboard bird-inlay accent strip.

---

## Desktop Showcase

<div align="center">
  <img src="preview.png" alt="Birds of a Feather - Paul's Flight Desktop Showcase — Plate 01, PRS Fastfetch & Neovim" width="100%" />
  <br />
  <em>Live Omarchy 4.6 desktop featuring Plate 01 (Birds of a Feather Trio), Ghostty with custom PRS Crest Fastfetch, and Neovim with Flamed Amber Gold → Bloodwood Crimson → Binding Cream active borders</em>
</div>

---

## Wallpaper Collection (`2880x1800` • Zero Distortion)

All **21 master wallpapers** in [`backgrounds/`](backgrounds/) are rendered at native `2880x1800` (16:10) with strict aspect-ratio containment (zero cropping, stretching, or squishing), a deep rosewood-grained `#120b0c` canvas with crimson studio vignette, warm ivory double outer framing (`#e8dfd1`) with corner ticks, and exact `#120b0c` outer margins for seamless multi-monitor edge extension.

| Plate 01 — Birds of a Feather Trio (Left) | Plate 02 — Luthiery Tonewood Vault (Right) |
| :---: | :---: |
| [![Plate 01 Birds of a Feather](assets/preview-offset-01.webp)](backgrounds/prs_01_birds_of_a_feather_left.webp) | [![Plate 02 Luthiery Tonewood Vault](assets/preview-offset-02.webp)](backgrounds/prs_02_luthiery_tonewood_vault_right.webp) |

| Plate 03 — Custom 24 Crimson Mango (Left) | Plate 17 — Luthiery Vault Showcase (Centered) |
| :---: | :---: |
| [![Plate 03 Custom 24 Crimson Mango](assets/preview-offset-03.webp)](backgrounds/prs_03_custom_24_crimson_mango_left.webp) | [![Plate 17 Luthiery Vault Showcase](assets/preview-showcase-17.webp)](backgrounds/prs_17_showcase_luthiery_vault.webp) |

<details>
<summary><strong>View All 21 Wallpaper Plates (15 Offset Luthiery + 6 Centered Showcase)</strong></summary>

1. [`prs_01_birds_of_a_feather_left.webp`](backgrounds/prs_01_birds_of_a_feather_left.webp) — Custom 24 Birds of a Feather Trio (Offset Left)
2. [`prs_02_luthiery_tonewood_vault_right.webp`](backgrounds/prs_02_luthiery_tonewood_vault_right.webp) — PRS Tonewood Vault Trio (Offset Right)
3. [`prs_03_custom_24_crimson_mango_left.webp`](backgrounds/prs_03_custom_24_crimson_mango_left.webp) — Custom 24 Crimson Mango (Offset Left)
4. [`prs_04_mccarty_594_amber_mango_right.webp`](backgrounds/prs_04_mccarty_594_amber_mango_right.webp) — McCarty 594 Amber Mango (Offset Right)
5. [`prs_05_pauls_guitar_limited_left.webp`](backgrounds/prs_05_pauls_guitar_limited_left.webp) — Paul's Guitar Limited (Offset Left)
6. [`prs_06_custom_24_piezo_right.webp`](backgrounds/prs_06_custom_24_piezo_right.webp) — Custom 24 Piezo (Offset Right)
7. [`prs_07_modern_eagle_v_left.webp`](backgrounds/prs_07_modern_eagle_v_left.webp) — Modern Eagle V (Offset Left)
8. [`prs_08_core_custom_24_charcoal_right.webp`](backgrounds/prs_08_core_custom_24_charcoal_right.webp) — Core Custom 24 Charcoal Blue (Offset Right)
9. [`prs_09_mccarty_594_hollowbody_left.webp`](backgrounds/prs_09_mccarty_594_hollowbody_left.webp) — McCarty 594 Hollowbody (Offset Left)
10. [`prs_10_astryx_limited_profile_right.webp`](backgrounds/prs_10_astryx_limited_profile_right.webp) — Astryx Limited Profile (Offset Right)
11. [`prs_11_private_stock_30th_left.webp`](backgrounds/prs_11_private_stock_30th_left.webp) — Private Stock 30th Hollowbody (Offset Left)
12. [`prs_12_tekton_quartet_right.webp`](backgrounds/prs_12_tekton_quartet_right.webp) — TEKTON Quartet (Offset Right)
13. [`prs_13_custom_24_08_abalone_left.webp`](backgrounds/prs_13_custom_24_08_abalone_left.webp) — Custom 24-08 Abalone (Offset Left)
14. [`prs_14_custom_24_floyd_archon_right.webp`](backgrounds/prs_14_custom_24_floyd_archon_right.webp) — Custom 24 Floyd & Archon (Offset Right)
15. [`prs_15_santana_honey_amber_left.webp`](backgrounds/prs_15_santana_honey_amber_left.webp) — Santana Honey Amber (Offset Left)
16. [`prs_16_showcase_birds_of_a_feather.webp`](backgrounds/prs_16_showcase_birds_of_a_feather.webp) — Showcase: Birds of a Feather Trio
17. [`prs_17_showcase_luthiery_vault.webp`](backgrounds/prs_17_showcase_luthiery_vault.webp) — Showcase: Luthiery Tonewood Vault
18. [`prs_18_showcase_mccarty_594_amber.webp`](backgrounds/prs_18_showcase_mccarty_594_amber.webp) — Showcase: McCarty 594 Amber Mango
19. [`prs_19_showcase_custom_24_piezo.webp`](backgrounds/prs_19_showcase_custom_24_piezo.webp) — Showcase: Custom 24 Piezo
20. [`prs_20_showcase_core_custom_24_blue.webp`](backgrounds/prs_20_showcase_core_custom_24_blue.webp) — Showcase: Core Custom 24 Charcoal Blue
21. [`prs_21_showcase_astryx_limited.webp`](backgrounds/prs_21_showcase_astryx_limited.webp) — Showcase: Astryx Limited

</details>

---

## Color Palette — "Bloodwood & Flamed Amber"

| Role | Name | Hex |
| :--- | :--- | :---: |
| Background | Deep Ebony Rosewood | `#120b0c` |
| Dark Surface | Aged Mahogany | `#1d1113` |
| Raised Surface (`color8`) | Dark Fretboard | `#291a1c` |
| Selection Background | Burst Wine | `#331619` |
| Foreground (`color7`) | Binding Cream | `#ebe2d8` |
| Bright Foreground (`color15`) | Pearl Inlay White | `#f7f1e8` |
| Muted | Muted Rosewood | `#8a7572` |
| Primary Accent (`color3`) | Flamed Amber Gold | `#d9a43b` |
| Bright Accent (`color11`) | Bright Honey Amber | `#f0be59` |
| Secondary Accent (`color1`) | Bloodwood Crimson | `#a8242c` |
| Bright Crimson (`color9`) | Bright Crimson Burst | `#cf3a43` |
| Green (`color2` / `color10`) | Abalone Sage / Bright Abalone | `#5e7d5a` / `#7da178` |
| Blue (`color4` / `color12`) | Charcoal Burst Blue / Bright Steel Blue | `#4f728f` / `#6e96b8` |
| Magenta (`color5` / `color13`) | Plum Mahogany / Bright Plum | `#944963` / `#b86380` |
| Cyan (`color6` / `color14`) | Nickel Hardware / Brushed Chrome | `#7c8c8e` / `#9fb0b2` |

---

## Installation

### Option 1: Omarchy CLI (Recommended)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-birds-of-a-feather
```

### Option 2: Manual / Full Local Install (Includes Multi-Monitor Adapter, GTK Hook & Strata Palette)

```bash
git clone https://github.com/techaeris/omarchy-theme-birds-of-a-feather.git
cd omarchy-theme-birds-of-a-feather
./install.sh
omarchy-theme-set birds-of-a-feather
```

### Bundled Companion Extras

#### 1. `PRS-Amber-Flight` Custom Cursor Pack (XCursor + Hyprcursor)

<div align="center">
  <img src="assets/cursor-preview.png" alt="PRS-Amber-Flight Custom Cursor Pack Preview — Bird-Wing Pick Pointer, Text, Grab, Resize & 8-Frame Rotating Golden Bird-Flight Wait Spinner" width="100%" />
  <br />
  <em>Dual multi-size XCursor (24/32/48px) &amp; native SVG Hyprcursor (<code>.hlc</code>) pack rendered on Deep Ebony Rosewood (<code>#120b0c</code>)</em>
</div>

<br />

```bash
mkdir -p ~/.local/share/icons
cp -a cursors/PRS-Amber-Flight ~/.local/share/icons/
hyprctl setcursor PRS-Amber-Flight 24
```

#### 2. Custom PRS Crest Fastfetch Layout

```bash
mkdir -p ~/.config/fastfetch
cp fastfetch/prs-birds.txt fastfetch/config.jsonc ~/.config/fastfetch/
```

#### 3. Lockscreen Explorer QML Designs (`PRSShowcase.qml` & `PRSFlight.qml`)

| Centered Showcase (`PRSShowcase.qml`) | Asymmetric Paul's Flight (`PRSFlight.qml`) |
| :---: | :---: |
| ![PRSShowcase Lockscreen](assets/lockscreen-prs-showcase.webp) | ![PRSFlight Lockscreen](assets/lockscreen-prs-flight.webp) |

<div align="center">
  <em>Two optional Lockscreen Explorer presets: Centered Crimson &amp; Ivory Showcase over Plate 16 &amp; Asymmetric Bottom-Left Paul's Flight with Fretboard Bird-Inlay Strip over Plate 02</em>
</div>

<br />

```bash
mkdir -p ~/.config/omarchy/lock-designs
cp lock-designs/PRSShowcase.qml lock-designs/PRSFlight.qml ~/.config/omarchy/lock-designs/
omarchy-shell lock rescanDesigns
```

#### 4. Custom ASCII Screensaver

<div align="center">
  <img src="assets/screensaver-preview.webp" alt="Birds of a Feather — Paul's Flight Custom ASCII Screensaver Preview" width="100%" />
  <br />
  <em>Custom Omarchy 4.6+ UTF-8 block-art screensaver (<code>screensaver/screensaver.txt</code>) featuring a soaring PRS fretboard-inlay-inspired bird silhouette, diamond fret binding rule, and sculpted <code>BIRDS OF A FEATHER</code> wordmark</em>
</div>

<br />

```bash
mkdir -p ~/.config/omarchy/branding
cp screensaver/screensaver.txt ~/.config/omarchy/branding/screensaver.txt
omarchy launch screensaver force
```

---

## License & Attribution

All theme configuration files, color palette definitions (`colors.toml`, `shell.toml`, `btop.theme`, `strata.toml`, `waybar.css`, `gtk.css`), generator and wallpaper-adaptation scripts (`scripts/`), custom `PRS-Amber-Flight` cursor pack (`cursors/`), Lockscreen Explorer QML presets (`lock-designs/`), `fastfetch` ASCII emblem and configuration (`fastfetch/`), and original branding hero banner (`assets/prs-banner.jpg`) are released under the **[MIT License](LICENSE)**.

> **Artwork Notice:** Underlying curated PRS Guitars photographs framed inside the wallpapers belong to their respective copyright holders and are not covered by the MIT License. This project is an independent, non-commercial fan tribute and is not affiliated with or endorsed by PRS Guitars.

---

<div align="center">
  <em>built by TECHAERIS</em>
</div>
