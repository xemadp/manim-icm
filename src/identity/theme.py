"""Edit this file to restyle every scene. Run Manim from the repository root."""
from pathlib import Path

import manimpango
from manim import DOWN, FadeIn, MathTex, Text, config

# Palette. Keep each role independent. Edit one line to change an accent.
BACKGROUND = "#181A1D"
CODE_BACKGROUND = "#111315"
TEXT = "#E2E0DA"
MUTED = "#A3A6AB"
ACCENT_PRIMARY = "#E5AE62"
ACCENT_SECONDARY = "#68B5A5"
ACCENT_CONTRAST = "#D77D72"
PALETTE = (BACKGROUND, CODE_BACKGROUND, TEXT, MUTED,
           ACCENT_PRIMARY, ACCENT_SECONDARY, ACCENT_CONTRAST)

# Install fonts system-wide or drop local TTF files into .venv/fonts/.
for path in (Path(__file__).resolve().parents[2] / ".venv/fonts").glob("*.ttf"):
    manimpango.register_font(str(path))

FONT_TEXT = "IBM Plex Sans"
FONT_CODE = "IBM Plex Mono"
HEADING_WEIGHT = "SEMIBOLD"
# MathTex uses the default Computer Modern family. Change its TeX template here.
MATH_TEMPLATE = config.tex_template
TITLE = 42
BODY = 27
LABEL = 21
CODE = 23
EQUATION = 36

# Keep the short edge constant. Manim receives the output resolution via -r.
PORTRAIT = config.pixel_height > config.pixel_width
SHORT_EDGE = 8
RATIO = config.pixel_width / config.pixel_height
config.frame_width = SHORT_EDGE * max(1, RATIO)
config.frame_height = SHORT_EDGE / min(1, RATIO)
config.background_color = BACKGROUND
MARGIN = 0.65
GAP = 0.32
PAD = 0.18
STROKE = 2.5
UNDERLINE = 0.07
PLOT_WIDTH = 6.3
PLOT_HEIGHT = 4.2
GUIDE_OPACITY = 0.35
TRAIL_FRACTION = 1 / 3
SWATCH = 0.64
PANEL_WIDTH = 6.4
PANEL_HEIGHT = 1.25
DOT_RADIUS = 0.14
ARROW_TIP = 0.16
PLOT_SCALE = 2.65
TRAIL_OPACITY = 0.72

# Seconds. These are shared motion settings and the default reading rhythm.
REVEAL = 0.6
MOVE = 0.8
REPLACE = 0.6
HOLD = 1.6
SHIFT = 0.16
# Beat budgets include animation time. Adjust to the recorded narration.
INTRO = 4
DETAIL = 6
SUMMARY = 4
DEMO = 6


def text(value, size=BODY, color=TEXT, *, code=False, heading=False):
    return Text(value, font=FONT_CODE if code else FONT_TEXT, font_size=size,
                color=color, weight=HEADING_WEIGHT if heading else "NORMAL",
                disable_ligatures=code)


def math(value):
    return MathTex(value, font_size=EQUATION, color=TEXT, tex_template=MATH_TEMPLATE)


def reveal(item):
    return FadeIn(item, shift=DOWN * SHIFT, run_time=REVEAL)
