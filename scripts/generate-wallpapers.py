#!/usr/bin/env python3
"""Generate all 21 high-DPI (2880x1800 @ 400 DPI, 0% distortion) wallpapers for
"Birds of a Feather - Paul's Flight" (`birds-of-a-feather`) Omarchy 4.6+ theme.

Architecture:
  - Strict aspect-ratio containment: zero stretching, squishing, or cropping of
    any source PRS Guitars photograph.
  - Deep Ebony Rosewood / Mahogany (#120b0c) canvas with subtle dark rosewood
    woodgrain and a deep crimson studio vignette, smoothly settling to exact
    #120b0c along the outer 48px perimeter for seamless multi-monitor edge
    extension (16:9, 21:9, 32:9, portrait).
  - Outer Framing: Fine warm ivory/cream double border (#e8dfd1) with delicate
    corner ticks framing the luthiery plate composition.
  - 15 Offset Luthiery Plates (prs_01..15, Odd = Art Left, Even = Art Right):
      • ~60% width framed artwork panel enclosed by a crisp crimson hairline
        border (#8c1d24) with a subtle golden-yellow PRS bird silhouette
        (#d9a43b) in the upper corner.
      • ~40% width typography column: circular golden-yellow (#d9a43b) PRS
        monogram crest encircled by "PAUL'S FLIGHT" and soaring birds, serif
        "BIRDS OF A FEATHER" in warm cream (#f2eae0), tracked uppercase
        "PAUL'S FLIGHT • A TRIBUTE TO PRS GUITARS" in golden yellow (#d9a43b),
        thin golden divider rule, "PLATE XX // FLAMED MAPLE & BIRD INLAYS" in
        muted rosewood (#9e8c87), horizontal fretboard line-art graphic with
        delicate bird-inlay silhouettes, and bottom signature "built by TECHAERIS".
  - 6 Full-Width Centered "Showcase" Variants (prs_16..21):
      • Centered double-bordered frame with lower centered title block for
        wide and multi-monitor setups.

Usage:
  uv run --with pillow --with numpy python3 scripts/generate-wallpapers.py \
      --source-dir source-art \
      --output-dir backgrounds
"""

from __future__ import annotations

import argparse
import concurrent.futures
import io
import math
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

WIDTH = 2880
HEIGHT = 1800
DPI = (400, 400)

# Bloodwood & Flamed Amber Palette
EBONY_ROSEWOOD = (18, 11, 12)     # #120b0c — Canvas base
DEEP_SHADOW = (10, 5, 6)          # #0a0506 — Deep recessed mat
AGED_MAHOGANY = (29, 17, 19)      # #1d1113 — Dark surface
DARK_FRETBOARD = (41, 26, 28)     # #291a1c — Fretboard / frame mat
BURST_WINE = (51, 22, 25)         # #331619 — Deep crimson studio vignette tint
CRIMSON_HAIRLINE = (140, 29, 36)  # #8c1d24 — Crisp crimson artwork hairline
BLOODWOOD = (168, 36, 44)         # #a8242c — Bloodwood Crimson accent
FLAMED_AMBER = (217, 164, 59)     # #d9a43b — Flamed Amber Gold primary accent
HONEY_AMBER = (240, 190, 89)      # #f0be59 — Bright Honey Amber specular accent
IVORY_CREAM = (232, 223, 209)     # #e8dfd1 — Fine warm ivory/cream double border
WARM_CREAM = (242, 234, 224)      # #f2eae0 — Serif title cream
PEARL_INLAY = (247, 241, 232)     # #f7f1e8 — Pearl highlight
MUTED_ROSEWOOD = (158, 140, 135)  # #9e8c87 — Plate label muted rosewood/slate
DARK_ROSEWOOD = (138, 117, 114)   # #8a7572 — Subtle secondary text

HEX_AMBER = "#d9a43b"
HEX_HONEY = "#f0be59"
HEX_CRIMSON = "#8c1d24"
HEX_BLOODWOOD = "#a8242c"
HEX_IVORY = "#e8dfd1"
HEX_CREAM = "#f2eae0"
HEX_MUTED = "#9e8c87"
HEX_EBONY = "#120b0c"
HEX_MAHOGANY = "#1d1113"

TITLE_LINE_1 = "BIRDS OF"
TITLE_LINE_2 = "A FEATHER"
TITLE_SINGLE = "BIRDS OF A FEATHER"
SUBTITLE_TEXT = "PAUL'S FLIGHT • A TRIBUTE TO PRS GUITARS"
BUILT_BY_TEXT = "built by TECHAERIS"


@dataclass(frozen=True)
class PlateSpec:
    plate_num: int
    slug: str
    filename: str
    layout: str  # "offset_left", "offset_right", "showcase"


PLATES: list[PlateSpec] = [
    # --- 15 Offset Luthiery Plates (Odd = Art Left, Even = Art Right) ---
    PlateSpec(1,  "birds_of_a_feather_left",        "01-custom-24-birds-of-a-feather.jpg",  "offset_left"),
    PlateSpec(2,  "luthiery_tonewood_vault_right",  "02-custom-24-luthiery-vault.jpg",      "offset_right"),
    PlateSpec(3,  "custom_24_crimson_mango_left",   "03-custom-24-crimson-mango.jpg",       "offset_left"),
    PlateSpec(4,  "mccarty_594_amber_mango_right",  "04-mccarty-594-amber-mango.jpg",       "offset_right"),
    PlateSpec(5,  "pauls_guitar_limited_left",      "05-pauls-guitar-limited.jpg",          "offset_left"),
    PlateSpec(6,  "custom_24_piezo_right",          "06-custom-24-piezo.jpg",               "offset_right"),
    PlateSpec(7,  "modern_eagle_v_left",            "07-modern-eagle-v.jpg",                "offset_left"),
    PlateSpec(8,  "core_custom_24_charcoal_right",  "08-core-custom-24-charcoal-blue.jpg",  "offset_right"),
    PlateSpec(9,  "mccarty_594_hollowbody_left",    "09-mccarty-594-hollowbody.jpg",        "offset_left"),
    PlateSpec(10, "astryx_limited_profile_right",   "10-astryx-limited-profile.jpg",        "offset_right"),
    PlateSpec(11, "private_stock_30th_left",        "11-private-stock-30th.jpg",            "offset_left"),
    PlateSpec(12, "tekton_quartet_right",           "12-tekton-quartet.jpg",                "offset_right"),
    PlateSpec(13, "custom_24_08_abalone_left",      "13-custom-24-08-abalone.jpg",          "offset_left"),
    PlateSpec(14, "custom_24_floyd_archon_right",   "14-custom-24-floyd-archon.jpg",        "offset_right"),
    PlateSpec(15, "santana_honey_amber_left",       "15-santana-honey-amber.jpg",           "offset_left"),

    # --- 6 Full-Width Centered "Showcase" Variants (Wide / Multi-Monitor) ---
    PlateSpec(16, "showcase_birds_of_a_feather",    "01-custom-24-birds-of-a-feather.jpg",  "showcase"),
    PlateSpec(17, "showcase_luthiery_vault",        "02-custom-24-luthiery-vault.jpg",      "showcase"),
    PlateSpec(18, "showcase_mccarty_594_amber",     "04-mccarty-594-amber-mango.jpg",       "showcase"),
    PlateSpec(19, "showcase_custom_24_piezo",       "06-custom-24-piezo.jpg",               "showcase"),
    PlateSpec(20, "showcase_core_custom_24_blue",   "08-core-custom-24-charcoal-blue.jpg",  "showcase"),
    PlateSpec(21, "showcase_astryx_limited",        "10-astryx-limited-profile.jpg",        "showcase"),
]


def resolve_font_path(candidates: list[str], fallback_pattern: str) -> str:
    for name in candidates:
        try:
            out = subprocess.check_output(
                ["fc-match", "-f", "%{file}\n%{family}", name],
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip().splitlines()
            if len(out) >= 2 and Path(out[0]).is_file():
                base = name.split(":")[0].lower()
                if base in out[1].lower():
                    return out[0]
        except Exception:
            continue
    out = subprocess.check_output(
        ["fc-match", "-f", "%{file}", fallback_pattern],
        text=True,
        stderr=subprocess.DEVNULL,
    ).strip()
    if out and Path(out).is_file():
        return out
    raise RuntimeError(f"Could not resolve font for {candidates}")


class FontBank:
    def __init__(self) -> None:
        # Refined luthiery editorial serif for "BIRDS OF A FEATHER"
        self.serif_display = resolve_font_path(
            [
                "Bodoni MT:style=Regular",
                "Baskerville Old Face:style=Regular",
                "Garamond:style=Regular",
                "Georgia:style=Regular",
                "Liberation Serif:style=Regular",
            ],
            "serif",
        )
        self.serif_bold = resolve_font_path(
            [
                "Bodoni MT:style=Bold",
                "Garamond:style=Bold",
                "Georgia:style=Bold",
                "Liberation Serif:style=Bold",
            ],
            "serif:bold",
        )
        # Clean tracked sans for uppercase subtitle
        self.sub_sans = resolve_font_path(
            [
                "Bahnschrift:style=SemiLight",
                "Adwaita Sans:weight=medium",
                "Liberation Sans:style=Regular",
            ],
            "sans",
        )
        # Crisp monospace for plate index & signature
        self.mono_med = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:style=Regular",
                "Adwaita Mono:weight=regular",
                "Liberation Mono",
            ],
            "monospace",
        )
        self.mono_bold = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:style=Bold",
                "Adwaita Mono:weight=bold",
                "Liberation Mono:weight=bold",
            ],
            "monospace:bold",
        )
        self._cache: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}

    def get(self, kind: str, size: int) -> ImageFont.FreeTypeFont:
        key = (kind, size)
        if key not in self._cache:
            self._cache[key] = ImageFont.truetype(getattr(self, kind), size)
        return self._cache[key]


def measure_tracked(font: ImageFont.FreeTypeFont, text: str, tracking: float) -> tuple[float, float]:
    if not text:
        return 0.0, 0.0
    total_w = 0.0
    max_h = 0.0
    for i, ch in enumerate(text):
        bbox = font.getbbox(ch)
        total_w += font.getlength(ch) + (tracking if i < len(text) - 1 else 0.0)
        max_h = max(max_h, bbox[3] - bbox[1])
    return total_w, max_h


def draw_tracked_text(
    draw: ImageDraw.ImageDraw,
    pos: tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, ...],
    tracking: float = 0.0,
    align: str = "left",
) -> float:
    total_w, _ = measure_tracked(font, text, tracking)
    x, y = pos
    if align == "center":
        x -= total_w / 2.0
    elif align == "right":
        x -= total_w
    cur_x = x
    for i, ch in enumerate(text):
        draw.text((cur_x, y), ch, font=font, fill=fill)
        cur_x += font.getlength(ch) + (tracking if i < len(text) - 1 else 0.0)
    return total_w


def render_svg_image(svg_markup: str, width: int, height: int) -> Image.Image:
    """Rasterize crisp vector SVG markup at exact pixel dimensions via rsvg-convert."""
    proc = subprocess.run(
        ["rsvg-convert", "-w", str(width), "-h", str(height)],
        input=svg_markup.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return Image.open(io.BytesIO(proc.stdout)).convert("RGBA")


# ---------------------------------------------------------------------------
# 1. Deep Mahogany / Ebony Canvas with Rosewood Grain & Crimson Studio Vignette
# ---------------------------------------------------------------------------

def make_rosewood_canvas(seed: int, layout: str) -> Image.Image:
    """Create a deep mahogany/ebony (#120b0c) canvas with subtle dark rosewood
    grain and a deep crimson studio vignette.

    Outer 48px perimeter smoothly settles to exact #120b0c so external monitor
    edge extension (16:9, 21:9, 32:9, portrait) is 100% seamless and borderless.
    """
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH].astype(np.float32)

    # Smooth edge fade -> exact #120b0c along outer 48px perimeter
    edge_x = np.minimum(xx, WIDTH - 1 - xx)
    edge_y = np.minimum(yy, HEIGHT - 1 - yy)
    edge_mask = np.clip(np.minimum(edge_x, edge_y) / 48.0, 0.0, 1.0)

    # Studio spotlight + deep crimson mahogany vignette
    cx = 0.34 if layout == "offset_left" else (0.66 if layout == "offset_right" else 0.50)
    cy = 0.48 if layout != "showcase" else 0.43
    nx = (xx / WIDTH) - cx
    ny = (yy / HEIGHT) - cy
    dist = np.sqrt((nx * 1.05) ** 2 + (ny * 1.25) ** 2)

    # Warm crimson-mahogany studio glow toward center, deepening into dark ebony at corners
    crimson_glow = (np.clip(1.0 - dist / 0.85, 0.0, 1.0) ** 2.0) * edge_mask
    # Subtle outer crimson ring vignette just inside the double border
    dist_center = np.sqrt(((xx / WIDTH) - 0.5) ** 2 + ((yy / HEIGHT) - 0.5) ** 2)
    vignette_dark = np.clip((dist_center - 0.32) / 0.42, 0.0, 1.0) * edge_mask

    # Subtle rosewood / flamed mahogany grain: elongated horizontal figure + gentle wave
    grain_low = rng.normal(0.0, 1.0, size=(HEIGHT // 4, WIDTH // 40)).astype(np.float32)
    grain_img = Image.fromarray(np.clip(grain_low * 36 + 128, 0, 255).astype(np.uint8), mode="L")
    wood_streaks = (
        np.asarray(grain_img.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR), dtype=np.float32) - 128.0
    ) / 36.0

    # Gentle organic rosewood pore wave
    phase = (seed % 23) * 0.41
    pore_wave = np.sin(yy * 0.038 + np.sin(xx * 0.0022 + phase) * 3.8).astype(np.float32)
    flame_ripple = np.sin(xx * 0.011 + np.sin(yy * 0.004 + phase) * 1.6).astype(np.float32)

    rosewood_figure = (wood_streaks * 1.55 + pore_wave * 0.72 + flame_ripple * 0.35) * edge_mask
    fine_grain = rng.normal(0.0, 0.90, size=(HEIGHT, WIDTH)).astype(np.float32) * edge_mask

    # Assemble deep mahogany/ebony (#120b0c) with crimson studio warmth
    r = EBONY_ROSEWOOD[0] + crimson_glow * 14.5 - vignette_dark * 4.5 + rosewood_figure * 2.5 + fine_grain * 0.85
    g = EBONY_ROSEWOOD[1] + crimson_glow * 3.4 - vignette_dark * 2.8 + rosewood_figure * 1.15 + fine_grain * 0.65
    b = EBONY_ROSEWOOD[2] + crimson_glow * 4.2 - vignette_dark * 2.8 + rosewood_figure * 1.25 + fine_grain * 0.68

    arr = np.stack([np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255)], axis=-1).astype(np.uint8)
    return Image.fromarray(arr, mode="RGB").convert("RGBA")


# ---------------------------------------------------------------------------
# 2. Artwork Preparation (Zero-Distortion Aspect Containment)
# ---------------------------------------------------------------------------

def prepare_artwork(
    src_path: Path,
    max_w: int,
    max_h: int,
    seed: int,
) -> tuple[Image.Image, float, float]:
    """Load source guitar photograph and scale strictly preserving native aspect ratio.

    Returns (prepared_rgb_image, native_aspect_ratio, rendered_aspect_ratio).
    Zero stretching, zero squishing, zero cropping.
    """
    with Image.open(src_path) as raw:
        rgb = raw.convert("RGB")
        src_w, src_h = rgb.size

    native_ar = src_w / src_h
    scale = min(max_w / src_w, max_h / src_h)
    new_w = max(1, int(round(src_w * scale)))
    new_h = max(1, int(round(src_h * scale)))

    if new_w > max_w:
        new_w = max_w
        new_h = max(1, int(round(new_w / native_ar)))
    if new_h > max_h:
        new_h = max_h
        new_w = max(1, int(round(new_h * native_ar)))

    resized = rgb.resize((new_w, new_h), Image.Resampling.LANCZOS)
    rendered_ar = new_w / new_h

    # Ultra-delicate studio grain for cohesive integration with the mahogany plate
    arr = np.asarray(resized, dtype=np.float32) / 255.0
    rng = np.random.default_rng(seed)
    grain = rng.normal(0.0, 0.003, size=(new_h, new_w, 1)).astype(np.float32)
    arr = np.clip(arr + grain, 0.0, 1.0)
    return Image.fromarray((arr * 255.0).astype(np.uint8), mode="RGB"), native_ar, rendered_ar


# ---------------------------------------------------------------------------
# 3. Vector PRS Bird Silhouettes, Circular Crest & Fretboard Line-Art
# ---------------------------------------------------------------------------

# Stylized PRS-inspired soaring bird silhouette paths (centered around 0,0, ~[-20..20])
PRS_BIRD_PATHS: list[str] = [
    # 0: Peregrine Falcon (swept dive wings, sleek tail)
    "M -18,-3 C -11,-8 -4,-7 1,-3 C 5,-10 12,-14 19,-12 C 13,-7 9,-2 5,2 C 9,4 13,6 15,8 C 9,7 4,5 0,4 C -5,7 -11,9 -17,8 C -11,5 -7,2 -4,0 C -9,-1 -14,-1 -18,-3 Z",
    # 1: Marsh Hawk (wide soaring arched wings)
    "M -20,2 C -14,-7 -6,-10 0,-4 C 5,-11 13,-12 20,-5 C 14,-4 9,-1 5,3 C 7,7 9,10 10,12 C 5,9 2,7 -1,6 C -5,9 -9,11 -13,12 C -9,8 -7,5 -5,2 C -10,1 -15,1 -20,2 Z",
    # 2: Ruby-Throated Hummingbird (hovering upright wings, needle beak)
    "M -15,-10 C -8,-7 -3,-3 0,1 C 3,-6 8,-12 14,-13 C 11,-6 7,-1 4,3 L 15,2 L 5,5 C 3,8 0,11 -4,14 C -4,9 -3,6 -2,4 C -8,3 -13,0 -15,-10 Z",
    # 3: Common Tern (forked swallow tail, gull-angle wings)
    "M -21,-6 C -13,-6 -6,-4 -1,-1 C 5,-7 13,-10 21,-9 C 15,-4 9,-1 4,2 C 8,6 12,10 14,13 C 8,10 3,7 0,5 C -3,8 -8,11 -13,13 C -9,9 -6,6 -4,3 C -10,1 -16,-2 -21,-6 Z",
    # 4: Cooper's Hawk (banking ascent)
    "M -18,5 C -13,-4 -6,-8 1,-4 C 7,-11 15,-11 20,-6 C 14,-3 9,0 4,3 C 7,6 10,9 11,11 C 5,9 1,7 -2,6 C -7,8 -12,9 -18,5 Z",
    # 5: Kite (graceful V-dihedral soar)
    "M -19,-9 C -11,-4 -5,-1 0,1 C 5,-3 12,-9 19,-11 C 14,-4 9,1 4,4 C 6,8 8,11 10,13 C 4,10 1,8 -1,6 C -5,9 -9,12 -14,13 C -10,8 -6,5 -4,3 C -10,0 -15,-4 -19,-9 Z",
    # 6: Sparrow Landing (flared wings, pitched tail)
    "M -16,-8 C -10,-6 -4,-3 0,0 C 5,-5 11,-8 17,-6 C 12,-2 7,1 3,4 C 6,8 8,11 9,13 C 3,10 0,8 -3,7 C -8,9 -12,9 -16,7 C -10,5 -6,3 -4,1 C -9,-1 -13,-4 -16,-8 Z",
    # 7: Storm Petrel (sweeping oceanic glide)
    "M -21,1 C -14,-5 -7,-7 0,-3 C 7,-9 14,-10 21,-4 C 14,-2 8,1 3,3 C 6,6 9,8 12,10 C 6,8 2,6 -1,5 C -6,7 -12,8 -18,7 C -12,5 -7,3 -4,1 C -10,1 -16,1 -21,1 Z",
    # 8: Hawk Landing (broad wing spread, majestic silhouette)
    "M -20,-4 C -13,-10 -5,-9 0,-3 C 6,-10 14,-11 20,-4 C 15,-1 10,2 5,4 C 8,8 10,11 11,13 C 5,10 2,7 0,6 C -3,8 -7,11 -12,13 C -9,9 -6,6 -5,3 C -11,2 -16,0 -20,-4 Z",
]


def make_corner_bird_svg(color: str = HEX_AMBER, accent: str = HEX_HONEY) -> str:
    """Delicate golden-yellow PRS-style soaring bird silhouette for artwork panel corner."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="120" height="84" viewBox="-30 -22 60 42">
  <defs>
    <linearGradient id="birdGold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{accent}"/>
      <stop offset="65%" stop-color="{color}"/>
      <stop offset="100%" stop-color="#b47e24"/>
    </linearGradient>
  </defs>
  <g transform="rotate(-14) scale(1.22)">
    <path d="{PRS_BIRD_PATHS[0]}" fill="url(#birdGold)" opacity="0.94"/>
    <path d="{PRS_BIRD_PATHS[0]}" fill="none" stroke="{HEX_EBONY}" stroke-width="0.6" opacity="0.45"/>
  </g>
</svg>"""


def make_prs_crest_svg(size: int = 340) -> str:
    """Circular golden-yellow (#d9a43b) crest/logo featuring a PRS monogram
    encircled by "PAUL'S FLIGHT" and a flight of golden bird silhouettes taking off.
    """
    # Place "PAUL'S FLIGHT" cleanly along the upper arc of the outer ring
    top_text = "PAUL'S FLIGHT"
    r_text = 123.0
    # Spread letters symmetrically across -64 deg to +64 deg from top (-90 deg)
    span_deg = 114.0
    step = span_deg / max(1, len(top_text) - 1)
    start_deg = -90.0 - span_deg / 2.0

    arc_letters: list[str] = []
    for i, ch in enumerate(top_text):
        ang_deg = start_deg + i * step
        ang_rad = math.radians(ang_deg)
        x = 170.0 + r_text * math.cos(ang_rad)
        y = 170.0 + r_text * math.sin(ang_rad)
        rot = ang_deg + 90.0
        safe_ch = "&apos;" if ch == "'" else ch
        arc_letters.append(
            f'<text x="{x:.2f}" y="{y:.2f}" transform="rotate({rot:.2f} {x:.2f} {y:.2f})" '
            f'text-anchor="middle" dominant-baseline="central" '
            f'font-family="Bodoni MT, Baskerville Old Face, Georgia, serif" '
            f'font-size="18.5" font-weight="600" fill="{HEX_AMBER}">{safe_ch}</text>'
        )

    # Bottom arc subtle text "EST. 1985 • LUTHIERY"
    bot_text = "LUTHIERY TRIBUTE"
    bot_span = 104.0
    bot_step = bot_span / max(1, len(bot_text) - 1)
    bot_start = 90.0 + bot_span / 2.0
    for i, ch in enumerate(bot_text):
        ang_deg = bot_start - i * bot_step
        ang_rad = math.radians(ang_deg)
        x = 170.0 + (r_text + 2.0) * math.cos(ang_rad)
        y = 170.0 + (r_text + 2.0) * math.sin(ang_rad)
        rot = ang_deg - 90.0
        arc_letters.append(
            f'<text x="{x:.2f}" y="{y:.2f}" transform="rotate({rot:.2f} {x:.2f} {y:.2f})" '
            f'text-anchor="middle" dominant-baseline="central" '
            f'font-family="JetBrainsMono Nerd Font, Adwaita Mono, monospace" '
            f'font-size="11.5" font-weight="500" fill="{HEX_MUTED}" opacity="0.92">{ch}</text>'
        )

    # Flight of 5 golden bird silhouettes soaring cleanly beneath PRS and out through the right gap
    flight_birds = [
        # (x, y, scale, rot, path_idx, opacity)
        (106, 224, 0.44, -18, 6, 0.80),
        (134, 214, 0.54, -16, 1, 0.88),
        (166, 206, 0.62, -14, 3, 0.94),
        (202, 196, 0.68, -20, 0, 0.98),
        (242, 182, 0.72, -24, 5, 1.00),
        (286, 166, 0.64, -22, 2, 0.96),
    ]
    birds_svg = []
    for bx, by, sc, rot, pidx, op in flight_birds:
        birds_svg.append(
            f'<g transform="translate({bx},{by}) rotate({rot}) scale({sc:.2f})" opacity="{op:.2f}">'
            f'<path d="{PRS_BIRD_PATHS[pidx]}" fill="url(#crestGold)"/>'
            f'</g>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 340 340">
  <defs>
    <linearGradient id="crestGold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{HEX_HONEY}"/>
      <stop offset="55%" stop-color="{HEX_AMBER}"/>
      <stop offset="100%" stop-color="#b57d24"/>
    </linearGradient>
    <radialGradient id="crestInner" cx="50%" cy="45%" r="55%">
      <stop offset="0%" stop-color="#281215" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="{HEX_EBONY}" stop-opacity="0.95"/>
    </radialGradient>
  </defs>

  <!-- Subtle outer compass ticks & filigree rings -->
  <circle cx="170" cy="170" r="148" fill="url(#crestInner)" stroke="url(#crestGold)" stroke-width="2.2"/>
  <circle cx="170" cy="170" r="141" fill="none" stroke="{HEX_AMBER}" stroke-width="0.9" opacity="0.65"/>
  <circle cx="170" cy="170" r="103" fill="none" stroke="{HEX_CRIMSON}" stroke-width="1.6" opacity="0.92"/>
  <circle cx="170" cy="170" r="97"  fill="none" stroke="url(#crestGold)" stroke-width="1.15" opacity="0.82"/>

  <!-- Left & right rosette diamond dividers on the text track -->
  <polygon points="47,166 51,170 47,174 43,170" fill="{HEX_HONEY}"/>
  <polygon points="293,166 297,170 293,174 289,170" fill="{HEX_HONEY}"/>

  <!-- Subtle diagonal flight trail arc inside inner medallion -->
  <path d="M 96,226 Q 186,210 278,168" fill="none" stroke="{HEX_AMBER}" stroke-width="1.1" stroke-dasharray="3 4" opacity="0.48"/>

  <!-- Circular PAUL'S FLIGHT & LUTHIERY TRIBUTE lettering -->
  {''.join(arc_letters)}

  <!-- Central PRS Serif Monogram (refined luthiery stamp) -->
  <text x="166" y="156" text-anchor="middle" dominant-baseline="central"
        font-family="Bodoni MT, Baskerville Old Face, Georgia, serif"
        font-size="64" font-weight="700" letter-spacing="5"
        fill="url(#crestGold)">PRS</text>
  <!-- Fine crimson accent rule beneath monogram -->
  <line x1="116" y1="184" x2="216" y2="184" stroke="{HEX_BLOODWOOD}" stroke-width="1.4" opacity="0.85"/>

  <!-- Flight of golden bird silhouettes taking off across & past the crest rim -->
  {''.join(birds_svg)}
</svg>"""


def make_fretboard_svg(width: int = 860, height: int = 128) -> str:
    """Subtle horizontal guitar fretboard line-art graphic populated with delicate
    PRS bird-inlay silhouettes running across the lower area of the typography column.
    """
    vb_w = 860
    vb_h = 128
    # Tapered rosewood fretboard geometry (nut on left, wider toward bridge on right)
    x0, x1 = 24.0, 836.0
    y_top_l, y_bot_l = 32.0, 96.0   # height 64 at nut
    y_top_r, y_bot_r = 22.0, 106.0  # height 84 at upper frets

    def y_edges(t: float) -> tuple[float, float]:
        return (
            y_top_l + (y_top_r - y_top_l) * t,
            y_bot_l + (y_bot_r - y_bot_l) * t,
        )

    # Fret positions (slightly logarithmic spacing like a real 24-fret neck)
    num_frets = 15
    fret_ts = [1.0 - (0.946 ** i) for i in range(num_frets + 1)]
    max_t = fret_ts[-1]
    fret_ts = [t / max_t for t in fret_ts]

    elements: list[str] = []

    # Subtle ebony/rosewood fretboard fill + ivory cream binding outline
    elements.append(
        f'<polygon points="{x0},{y_top_l} {x1},{y_top_r} {x1},{y_bot_r} {x0},{y_bot_l}" '
        f'fill="{HEX_MAHOGANY}" fill-opacity="0.58" stroke="{HEX_IVORY}" stroke-opacity="0.55" stroke-width="1.5"/>'
    )
    # Crimson inner binding purfling line
    elements.append(
        f'<polygon points="{x0+3},{y_top_l+3} {x1-3},{y_top_r+3} {x1-3},{y_bot_r-3} {x0+3},{y_bot_l-3}" '
        f'fill="none" stroke="{HEX_CRIMSON}" stroke-opacity="0.65" stroke-width="0.9"/>'
    )

    # Ivory bone nut at x0
    elements.append(
        f'<line x1="{x0+6}" y1="{y_top_l+1}" x2="{x0+6}" y2="{y_bot_l-1}" '
        f'stroke="{HEX_CREAM}" stroke-width="3.2" stroke-opacity="0.82"/>'
    )

    # Fret wires (metallic nickel-amber hairlines)
    for idx in range(1, num_frets):
        t = fret_ts[idx]
        fx = x0 + 6 + (x1 - x0 - 10) * t
        yt, yb = y_edges(t)
        elements.append(
            f'<line x1="{fx:.2f}" y1="{yt+2:.2f}" x2="{fx:.2f}" y2="{yb-2:.2f}" '
            f'stroke="{HEX_MUTED}" stroke-width="1.05" stroke-opacity="0.52"/>'
        )

    # 6 guitar strings (graduated fine thicknesses from treble E to bass E)
    for s in range(6):
        frac = (s + 0.5) / 6.0
        sy_l = y_top_l + 6 + (y_bot_l - y_top_l - 12) * frac
        sy_r = y_top_r + 6 + (y_bot_r - y_top_r - 12) * frac
        sw = 0.55 + s * 0.14
        elements.append(
            f'<line x1="{x0+4:.2f}" y1="{sy_l:.2f}" x2="{x1-2:.2f}" y2="{sy_r:.2f}" '
            f'stroke="{HEX_IVORY}" stroke-width="{sw:.2f}" stroke-opacity="0.22"/>'
        )

    # Delicate PRS bird inlays centered in classic inlay frets (1, 3, 5, 7, 9, 12, 14)
    inlay_frets = [
        (1,  0, 0.52, -16),
        (3,  1, 0.62, -12),
        (5,  2, 0.64, -8),
        (7,  3, 0.66, -10),
        (9,  4, 0.64, -14),
        (12, 8, 0.72, -6),   # 12th fret iconic soaring hawk
        (14, 5, 0.56, -18),
    ]
    for fret_idx, bird_idx, sc, rot in inlay_frets:
        if fret_idx >= len(fret_ts):
            continue
        t_mid = (fret_ts[fret_idx - 1] + fret_ts[fret_idx]) * 0.5
        bx = x0 + 6 + (x1 - x0 - 10) * t_mid
        yt, yb = y_edges(t_mid)
        by = (yt + yb) * 0.5
        elements.append(
            f'<g transform="translate({bx:.2f},{by:.2f}) rotate({rot}) scale({sc:.2f})">'
            f'<path d="{PRS_BIRD_PATHS[bird_idx]}" fill="url(#inlayGold)" stroke="{HEX_EBONY}" stroke-width="0.7" opacity="0.92"/>'
            f'</g>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {vb_w} {vb_h}">
  <defs>
    <linearGradient id="inlayGold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{HEX_CREAM}"/>
      <stop offset="40%" stop-color="{HEX_HONEY}"/>
      <stop offset="100%" stop-color="{HEX_AMBER}"/>
    </linearGradient>
  </defs>
  {''.join(elements)}
</svg>"""


# ---------------------------------------------------------------------------
# 4. Outer Ivory Double Border, Corner Ticks & Crimson-Framed Artwork Panel
# ---------------------------------------------------------------------------

def draw_outer_ivory_frame(canvas: Image.Image) -> Image.Image:
    """Draw the fine warm ivory/cream (#e8dfd1) double border with delicate corner
    ticks framing the full luthiery composition (inset past the 48px seamless edge).
    """
    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    # Outer double border inset at 58px & 68px (keeps outer 48px exact #120b0c)
    o0, o1 = 58, 68
    bx0, by0, bx1, by1 = o0, o0, WIDTH - 1 - o0, HEIGHT - 1 - o0
    ix0, iy0, ix1, iy1 = o1, o1, WIDTH - 1 - o1, HEIGHT - 1 - o1

    d.rectangle([bx0, by0, bx1, by1], outline=(*IVORY_CREAM, 165), width=1)
    d.rectangle([ix0, iy0, ix1, iy1], outline=(*IVORY_CREAM, 95), width=1)

    # Delicate corner ticks & mitered ivory/gold ornaments at all four corners
    tick = 26
    gold = (*FLAMED_AMBER, 210)
    ivory = (*IVORY_CREAM, 230)
    for (cx, cy, sx, sy) in [
        (bx0, by0, 1, 1),
        (bx1, by0, -1, 1),
        (bx0, by1, 1, -1),
        (bx1, by1, -1, -1),
    ]:
        # Reinforced ivory corner brackets on outer rule
        d.line([(cx, cy), (cx + sx * tick, cy)], fill=ivory, width=2)
        d.line([(cx, cy), (cx, cy + sy * tick)], fill=ivory, width=2)
        # Fine golden registration ticks extending slightly inward at the double-border corner
        d.line([(cx + sx * 10, cy + sy * 10), (cx + sx * 22, cy + sy * 10)], fill=gold, width=1)
        d.line([(cx + sx * 10, cy + sy * 10), (cx + sx * 10, cy + sy * 22)], fill=gold, width=1)
        # Tiny corner diamond dot
        dx = cx + sx * 5
        dy = cy + sy * 5
        d.polygon([(dx, dy - 2), (dx + 2, dy), (dx, dy + 2), (dx - 2, dy)], fill=gold)

    return Image.alpha_composite(canvas, ov)


def add_drop_shadow(
    canvas: Image.Image,
    box: tuple[int, int, int, int],
    blur: int = 38,
    alpha: int = 220,
    offset: tuple[int, int] = (0, 16),
) -> Image.Image:
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    x0, y0, x1, y1 = box
    ox, oy = offset
    sd.rectangle([x0 + ox, y0 + oy, x1 + ox, y1 + oy], fill=(5, 2, 3, alpha))
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur))
    return Image.alpha_composite(canvas, shadow)


def mount_luthiery_panel(
    canvas: Image.Image,
    panel_box: tuple[int, int, int, int],
    art_img: Image.Image,
    bird_img: Image.Image,
    double_border: bool = False,
    bird_corner: str = "top_right",
) -> Image.Image:
    """Mount uncropped guitar photograph inside a dark mahogany mat enclosed by
    a crisp crimson hairline border (#8c1d24), with a subtle golden-yellow PRS
    bird silhouette (#d9a43b) in the upper corner.
    """
    px0, py0, px1, py1 = panel_box
    canvas = add_drop_shadow(canvas, panel_box, blur=40, alpha=225, offset=(0, 16))

    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    # Optional outer ivory/mahogany double border for centered Showcase variants
    if double_border:
        d.rectangle([px0 - 14, py0 - 14, px1 + 14, py1 + 14], outline=(*IVORY_CREAM, 175), width=1)
        d.rectangle([px0 - 8, py0 - 8, px1 + 8, py1 + 8], outline=(*AGED_MAHOGANY, 255), width=5)
        d.rectangle([px0 - 8, py0 - 8, px1 + 8, py1 + 8], outline=(*FLAMED_AMBER, 130), width=1)

    # Dark mahogany outer molding
    d.rectangle([px0, py0, px1, py1], fill=(*AGED_MAHOGANY, 255))
    d.rectangle([px0, py0, px1, py1], outline=(*IVORY_CREAM, 115), width=1)

    molding_w = 16
    mat_x0, mat_y0 = px0 + molding_w, py0 + molding_w
    mat_x1, mat_y1 = px1 - molding_w, py1 - molding_w

    # Deep ebony mat inside the molding
    d.rectangle([mat_x0, mat_y0, mat_x1, mat_y1], fill=(*DEEP_SHADOW, 255))
    # Crisp crimson hairline border (#8c1d24)
    d.rectangle([mat_x0, mat_y0, mat_x1, mat_y1], outline=(*CRIMSON_HAIRLINE, 255), width=2)

    # Delicate corner ticks on the panel frame
    tick_len = 18
    gap = 10
    reg_pad = 16 if double_border else 0
    rx0, ry0, rx1, ry1 = px0 - reg_pad, py0 - reg_pad, px1 + reg_pad, py1 + reg_pad
    tick_col = (*IVORY_CREAM, 125)
    d.line([(rx0 - gap - tick_len, ry0), (rx0 - gap, ry0)], fill=tick_col, width=1)
    d.line([(rx0, ry0 - gap - tick_len), (rx0, ry0 - gap)], fill=tick_col, width=1)
    d.line([(rx1 + gap, ry0), (rx1 + gap + tick_len, ry0)], fill=tick_col, width=1)
    d.line([(rx1, ry0 - gap - tick_len), (rx1, ry0 - gap)], fill=tick_col, width=1)
    d.line([(rx0 - gap - tick_len, ry1), (rx0 - gap, ry1)], fill=tick_col, width=1)
    d.line([(rx0, ry1 + gap), (rx0, ry1 + gap + tick_len)], fill=tick_col, width=1)
    d.line([(rx1 + gap, ry1), (rx1 + gap + tick_len, ry1)], fill=tick_col, width=1)
    d.line([(rx1, ry1 + gap), (rx1, ry1 + gap + tick_len)], fill=tick_col, width=1)

    canvas = Image.alpha_composite(canvas, ov)

    # Center strictly aspect-ratio-preserved artwork inside the matted opening
    aw, ah = art_img.size
    inner_w = mat_x1 - mat_x0
    inner_h = mat_y1 - mat_y0
    ax = mat_x0 + (inner_w - aw) // 2
    ay = mat_y0 + (inner_h - ah) // 2

    canvas.paste(art_img.convert("RGBA"), (ax, ay))

    # Crisp crimson hairline border directly hugging the guitar photograph + inner crimson mat line
    art_edge = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ad = ImageDraw.Draw(art_edge)
    ad.rectangle([ax - 2, ay - 2, ax + aw + 1, ay + ah + 1], outline=(*CRIMSON_HAIRLINE, 250), width=2)
    ad.rectangle([mat_x0, mat_y0, mat_x1, mat_y1], outline=(*CRIMSON_HAIRLINE, 235), width=1)

    # Small golden-yellow PRS bird silhouette subtly positioned in the upper corner
    bw, bh = bird_img.size
    if bird_corner == "top_right":
        bx = ax + aw - bw - 14
    else:
        bx = ax + 14
    by = ay + 12

    # Subtle dark halo pill behind bird for readability on bright studio shots
    halo = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse([bx - 8, by - 4, bx + bw + 8, by + bh + 4], fill=(18, 11, 12, 130))
    halo = halo.filter(ImageFilter.GaussianBlur(10))
    canvas = Image.alpha_composite(canvas, halo)
    canvas = Image.alpha_composite(canvas, art_edge)
    canvas.alpha_composite(bird_img, (bx, by))
    return canvas


# ---------------------------------------------------------------------------
# 5. Layout A: Offset Luthiery Layout (~60% Framed Artwork / ~40% Typography)
# ---------------------------------------------------------------------------

def render_offset_plate(
    spec: PlateSpec,
    src_path: Path,
    fonts: FontBank,
    crest_img: Image.Image,
    fretboard_img: Image.Image,
    corner_bird_img: Image.Image,
) -> tuple[Image.Image, float, float]:
    canvas = make_rosewood_canvas(seed=198500 + spec.plate_num * 47, layout=spec.layout)
    canvas = draw_outer_ivory_frame(canvas)

    margin_x = 132
    margin_y = 122
    gutter = 86

    usable_w = WIDTH - margin_x * 2 - gutter
    panel_w = int(round(usable_w * 0.59))
    typo_w = usable_w - panel_w
    panel_h = HEIGHT - margin_y * 2

    if spec.layout == "offset_left":
        panel_x0 = margin_x
        typo_x0 = panel_x0 + panel_w + gutter
        bird_corner = "top_right"
    else:
        typo_x0 = margin_x
        panel_x0 = typo_x0 + typo_w + gutter
        bird_corner = "top_left"

    zone_box = (panel_x0, margin_y, panel_x0 + panel_w, margin_y + panel_h)

    # 16px mahogany molding + 18px crimson-lined ebony mat = 34px per side
    frame_pad = 34
    max_art_w = panel_w - frame_pad * 2
    max_art_h = panel_h - frame_pad * 2

    art_img, native_ar, rendered_ar = prepare_artwork(
        src_path=src_path,
        max_w=max_art_w,
        max_h=max_art_h,
        seed=1985 + spec.plate_num * 19,
    )

    aw, ah = art_img.size
    fitted_w = aw + frame_pad * 2
    fitted_h = ah + frame_pad * 2
    zx0, zy0, zx1, zy1 = zone_box
    fx0 = zx0 + ((zx1 - zx0) - fitted_w) // 2
    fy0 = zy0 + ((zy1 - zy0) - fitted_h) // 2
    panel_box = (fx0, fy0, fx0 + fitted_w, fy0 + fitted_h)

    canvas = mount_luthiery_panel(
        canvas,
        panel_box,
        art_img,
        bird_img=corner_bird_img,
        double_border=False,
        bird_corner=bird_corner,
    )

    # --- ~40% Typography Column ---
    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    typo_cx = typo_x0 + typo_w / 2.0

    # Fonts sized cleanly for the ~1030px wide column
    f_title = fonts.get("serif_display", 104)
    f_sub = fonts.get("sub_sans", 24)
    f_plate = fonts.get("mono_bold", 21)
    f_sig = fonts.get("mono_med", 20)

    title_tracking = 12.0
    for line in (TITLE_LINE_1, TITLE_LINE_2):
        tw, _ = measure_tracked(f_title, line, title_tracking)
        if tw > typo_w - 48:
            sc = (typo_w - 48) / tw
            f_title = fonts.get("serif_display", int(104 * sc))
            title_tracking *= sc

    sub_tracking = 4.2
    sw, _ = measure_tracked(f_sub, SUBTITLE_TEXT, sub_tracking)
    if sw > typo_w - 36:
        sc = (typo_w - 36) / sw
        f_sub = fonts.get("sub_sans", int(24 * sc))
        sub_tracking *= sc

    crest_w, crest_h = crest_img.size
    fb_w, fb_h = fretboard_img.size

    # Measure total vertical height of the typography composition
    line1_h = f_title.getbbox(TITLE_LINE_1)[3]
    line2_h = f_title.getbbox(TITLE_LINE_2)[3]
    gap_crest_title = 46
    gap_title_lines = 14
    gap_title_sub = 36
    sub_h = 30
    gap_sub_rule = 34
    gap_rule_plate = 34
    plate_h = 26
    gap_plate_fb = 64

    total_h = (
        crest_h
        + gap_crest_title
        + line1_h
        + gap_title_lines
        + line2_h
        + gap_title_sub
        + sub_h
        + gap_sub_rule
        + 2
        + gap_rule_plate
        + plate_h
        + gap_plate_fb
        + fb_h
    )
    cur_y = (HEIGHT - total_h) / 2.0 - 14.0

    # 1. Circular golden-yellow PRS crest ("PAUL'S FLIGHT" + soaring birds)
    ov.alpha_composite(crest_img, (int(round(typo_cx - crest_w / 2.0)), int(round(cur_y))))
    cur_y += crest_h + gap_crest_title

    # 2. Title: "BIRDS OF A FEATHER" in crisp warm cream (#f2eae0) serif
    draw_tracked_text(
        d, (typo_cx, cur_y), TITLE_LINE_1, f_title, (*WARM_CREAM, 255),
        tracking=title_tracking, align="center",
    )
    cur_y += line1_h + gap_title_lines
    draw_tracked_text(
        d, (typo_cx, cur_y), TITLE_LINE_2, f_title, (*WARM_CREAM, 255),
        tracking=title_tracking, align="center",
    )
    cur_y += line2_h + gap_title_sub

    # 3. Subtitle: "PAUL'S FLIGHT • A TRIBUTE TO PRS GUITARS" in tracked uppercase golden yellow (#d9a43b)
    draw_tracked_text(
        d, (typo_cx, cur_y), SUBTITLE_TEXT, f_sub, (*FLAMED_AMBER, 250),
        tracking=sub_tracking, align="center",
    )
    cur_y += sub_h + gap_sub_rule

    # 4. Thin horizontal divider rule in golden yellow (#d9a43b) with subtle crimson-gold diamond
    rule_w = min(typo_w - 110, 680)
    d.line([(typo_cx - rule_w / 2.0, cur_y), (typo_cx + rule_w / 2.0, cur_y)], fill=(*FLAMED_AMBER, 240), width=1)
    d.polygon([
        (typo_cx, cur_y - 4), (typo_cx + 5, cur_y),
        (typo_cx, cur_y + 4), (typo_cx - 5, cur_y),
    ], fill=(*HONEY_AMBER, 255))
    cur_y += 2 + gap_rule_plate

    # 5. Sequential plate label: "PLATE [XX] // FLAMED MAPLE & BIRD INLAYS" in muted rosewood (#9e8c87)
    plate_label = f"PLATE {spec.plate_num:02d} // FLAMED MAPLE & BIRD INLAYS"
    draw_tracked_text(
        d, (typo_cx, cur_y), plate_label, f_plate, (*MUTED_ROSEWOOD, 255),
        tracking=3.2, align="center",
    )
    cur_y += plate_h + gap_plate_fb

    # 6. Subtle horizontal fretboard line-art graphic with delicate bird-inlay silhouettes
    fb_x = int(round(typo_cx - fb_w / 2.0))
    fb_y = int(round(cur_y))
    ov.alpha_composite(fretboard_img, (fb_x, fb_y))

    # 7. Bottom signature: "built by TECHAERIS"
    sig_y = HEIGHT - margin_y - 10
    if spec.layout == "offset_left":
        draw_tracked_text(
            d, (WIDTH - margin_x, sig_y), BUILT_BY_TEXT, f_sig,
            (*MUTED_ROSEWOOD, 225), tracking=2.4, align="right",
        )
    else:
        draw_tracked_text(
            d, (margin_x, sig_y), BUILT_BY_TEXT, f_sig,
            (*MUTED_ROSEWOOD, 225), tracking=2.4, align="left",
        )

    canvas = Image.alpha_composite(canvas, ov)
    return canvas.convert("RGB"), native_ar, rendered_ar


# ---------------------------------------------------------------------------
# 6. Layout B: Full-Width Centered "Showcase" Variants (Plates 16–21)
# ---------------------------------------------------------------------------

def render_showcase_plate(
    spec: PlateSpec,
    src_path: Path,
    fonts: FontBank,
    small_crest_img: Image.Image,
    small_fb_img: Image.Image,
    corner_bird_img: Image.Image,
) -> tuple[Image.Image, float, float]:
    canvas = make_rosewood_canvas(seed=198500 + spec.plate_num * 47, layout="showcase")
    canvas = draw_outer_ivory_frame(canvas)

    margin_x = 180
    top_y = 104
    zone_w = WIDTH - margin_x * 2
    zone_h = 1150

    frame_pad = 34
    max_art_w = zone_w - frame_pad * 2
    max_art_h = zone_h - frame_pad * 2

    art_img, native_ar, rendered_ar = prepare_artwork(
        src_path=src_path,
        max_w=max_art_w,
        max_h=max_art_h,
        seed=1985 + spec.plate_num * 19,
    )

    aw, ah = art_img.size
    fitted_w = aw + frame_pad * 2
    fitted_h = ah + frame_pad * 2
    fx0 = margin_x + (zone_w - fitted_w) // 2
    fy0 = top_y + (zone_h - fitted_h) // 2
    panel_box = (fx0, fy0, fx0 + fitted_w, fy0 + fitted_h)

    canvas = mount_luthiery_panel(
        canvas,
        panel_box,
        art_img,
        bird_img=corner_bird_img,
        double_border=True,
        bird_corner="top_right",
    )

    # --- Lower Centered Showcase Title Block ---
    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    cx = WIDTH / 2.0
    base_y = top_y + zone_h + 30

    f_title = fonts.get("serif_display", 78)
    f_sub = fonts.get("sub_sans", 24)
    f_plate = fonts.get("mono_bold", 20)
    f_sig = fonts.get("mono_med", 19)

    # Compact circular PRS crest centered above lower title block
    cw, ch = small_crest_img.size
    ov.alpha_composite(small_crest_img, (int(round(cx - cw / 2.0)), int(round(base_y))))

    # Wide serif "BIRDS OF A FEATHER"
    title_y = base_y + ch + 14
    draw_tracked_text(
        d, (cx, title_y), TITLE_SINGLE, f_title, (*WARM_CREAM, 255),
        tracking=14.0, align="center",
    )

    # Subtitle in tracked uppercase golden yellow
    sub_y = title_y + f_title.getbbox(TITLE_SINGLE)[3] + 18
    draw_tracked_text(
        d, (cx, sub_y), SUBTITLE_TEXT, f_sub, (*FLAMED_AMBER, 250),
        tracking=5.5, align="center",
    )

    # Thin golden horizontal divider rule
    rule_y = sub_y + 38
    rule_w = 820
    d.line([(cx - rule_w / 2.0, rule_y), (cx + rule_w / 2.0, rule_y)], fill=(*FLAMED_AMBER, 240), width=1)
    d.polygon([
        (cx, rule_y - 4), (cx + 5, rule_y),
        (cx, rule_y + 4), (cx - 5, rule_y),
    ], fill=(*HONEY_AMBER, 255))

    # Plate index
    plate_y = rule_y + 18
    plate_label = f"PLATE {spec.plate_num:02d} // FLAMED MAPLE & BIRD INLAYS  ·  SHOWCASE"
    draw_tracked_text(
        d, (cx, plate_y), plate_label, f_plate, (*MUTED_ROSEWOOD, 250),
        tracking=3.4, align="center",
    )

    # Subtle compact fretboard bird-inlay accent along bottom-left balance
    fb_w, fb_h = small_fb_img.size
    ov.alpha_composite(small_fb_img, (margin_x, HEIGHT - 134))

    # Bottom right signature
    draw_tracked_text(
        d, (WIDTH - margin_x, HEIGHT - 110), BUILT_BY_TEXT, f_sig,
        (*MUTED_ROSEWOOD, 225), tracking=2.4, align="right",
    )

    canvas = Image.alpha_composite(canvas, ov)
    return canvas.convert("RGB"), native_ar, rendered_ar


# ---------------------------------------------------------------------------
# 7. Parallel Generation Driver & Strict Verification
# ---------------------------------------------------------------------------

def render_one(args: tuple[PlateSpec, Path, Path, str]) -> tuple[str, tuple[int, int], float, float]:
    spec, src_dir, out_dir, fmt = args
    fonts = FontBank()
    src_path = src_dir / spec.filename
    if not src_path.is_file():
        raise FileNotFoundError(f"Missing source artwork: {src_path}")

    corner_bird = render_svg_image(make_corner_bird_svg(), 92, 64)

    if spec.layout == "showcase":
        small_crest = render_svg_image(make_prs_crest_svg(156), 156, 156)
        small_fb = render_svg_image(make_fretboard_svg(440, 66), 440, 66)
        img, native_ar, rendered_ar = render_showcase_plate(
            spec, src_path, fonts, small_crest, small_fb, corner_bird,
        )
    else:
        crest = render_svg_image(make_prs_crest_svg(310), 310, 310)
        fretboard = render_svg_image(make_fretboard_svg(820, 122), 820, 122)
        img, native_ar, rendered_ar = render_offset_plate(
            spec, src_path, fonts, crest, fretboard, corner_bird,
        )

    ext = "webp" if fmt == "webp" else "png"
    out_name = f"prs_{spec.plate_num:02d}_{spec.slug}.{ext}"
    out_path = out_dir / out_name
    if fmt == "webp":
        img.save(out_path, format="WEBP", quality=93, method=6)
    else:
        img.save(out_path, format="PNG", dpi=DPI, compress_level=6)
    return out_name, img.size, native_ar, rendered_ar


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate Birds of a Feather - Paul's Flight 2880x1800 @ 400 DPI wallpapers"
    )
    parser.add_argument("--source-dir", type=Path, default=Path("source-art"), help="Directory containing source artwork")
    parser.add_argument("--output-dir", type=Path, default=Path("backgrounds"), help="Output directory for master wallpapers")
    parser.add_argument("--format", choices=["webp", "png"], default="webp", help="Output image format (default: webp)")
    parser.add_argument("--workers", type=int, default=6, help="Parallel worker processes")
    args = parser.parse_args()

    src_dir = args.source_dir.resolve()
    out_dir = args.output_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    jobs = [(spec, src_dir, out_dir, args.format) for spec in PLATES]
    print(f"Generating {len(jobs)} Birds of a Feather master wallpapers ({WIDTH}x{HEIGHT} @ {DPI[0]} DPI)...")

    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as pool:
        for out_name, size, native_ar, rendered_ar in pool.map(render_one, jobs):
            delta = abs(native_ar - rendered_ar)
            assert size == (WIDTH, HEIGHT), f"{out_name} wrong size: {size}"
            assert delta < 0.005, f"{out_name} aspect distortion detected: {native_ar:.4f} vs {rendered_ar:.4f}"
            print(f"  [OK] {out_name:48s} {size[0]}x{size[1]}  AR {native_ar:.3f}->{rendered_ar:.3f} (Δ={delta:.4f})")

    print(f"Successfully generated all {len(jobs)} high-DPI wallpapers in {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
