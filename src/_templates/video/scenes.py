"""Local entry point. Replace the placeholder after storyboard approval."""
from pathlib import Path

from manim import Scene
from src.identity import theme as t


class Video(Scene):
    def construct(self):
        voice = Path(__file__).with_name("voice.wav")
        if voice.is_file():
            self.add_sound(str(voice.resolve()))
        title = t.text("TODO", t.TITLE, t.ACCENT_PRIMARY, heading=True)
        self.play(t.reveal(title))
        self.wait(t.HOLD)
