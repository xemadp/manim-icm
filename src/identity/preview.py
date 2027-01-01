"""Visual proof sheet for the shared theme."""
from manim import DOWN, RIGHT, Rectangle, ReplacementTransform, Scene, Square, VGroup
from src.identity import theme as t


class Preview(Scene):
    def construct(self):
        title = t.text("Visual identity", t.TITLE, heading=True)
        prose = t.text("Motion follows meaning.", color=t.MUTED)
        chips = VGroup(*(Square(side_length=t.SWATCH, color=t.MUTED,
                                stroke_width=t.STROKE, fill_color=c, fill_opacity=1)
                         for c in t.PALETTE)).arrange(RIGHT, buff=t.PAD)
        bar = Rectangle(width=t.SWATCH, height=t.UNDERLINE,
                        color=t.ACCENT_PRIMARY, fill_opacity=1, stroke_width=0)
        bar.next_to(chips[0], DOWN, buff=t.PAD)
        panel = Rectangle(width=t.PANEL_WIDTH, height=t.PANEL_HEIGHT,
                          color=t.CODE_BACKGROUND, fill_opacity=1, stroke_width=0)
        line = VGroup(*(t.text(s, t.CODE, c, code=True) for s, c in [
            ("01", t.MUTED), ("return", t.ACCENT_PRIMARY), ("mass", t.TEXT),
            ("*", t.ACCENT_CONTRAST), ("a", t.ACCENT_SECONDARY)
        ])).arrange(RIGHT, buff=t.PAD)
        formula = t.math(r"F = m a")
        page = VGroup(title, prose, VGroup(chips, bar), VGroup(panel, line), formula)
        page.arrange(DOWN, buff=t.GAP * (2 if t.PORTRAIT else 1))
        self.play(t.reveal(page))
        self.wait(t.HOLD)
        self.play(bar.animate.match_x(chips[-1]), run_time=t.MOVE)
        self.play(ReplacementTransform(formula, t.math(r"a = F / m").move_to(formula)),
                  run_time=t.REPLACE)
        self.wait(t.HOLD)
