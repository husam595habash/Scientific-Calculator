
import tkinter as tk

from ui import theme
from ui.widgets.shapes import rounded_rect


class Display(tk.Canvas):
    def __init__(self, parent, radius=18):
        super().__init__(parent, height=120, bg=parent["bg"], highlightthickness=0)
        self.radius = radius
        self.expression = ""
        self.result = "0"

        self.bind("<Configure>", lambda event: self.draw())

    def set_expression(self, text):
        self.expression = text
        self.draw()

    def set_result(self, text):
        self.result = text
        self.draw()

    def draw(self):
        self.delete("all")
        w, h = self.winfo_width(), self.winfo_height()

        rounded_rect(self, 0, 0, w, h, self.radius, theme.DISPLAY_BG)

        self.create_text(
            w - 16, 32,
            text=self.expression,
            anchor="e",
            font=theme.FONT_EXPRESSION,
            fill=theme.TEXT_MUTED
        )

        self.create_text(
            w - 16, h - 38,
            text=self.result,
            anchor="e",
            font=theme.FONT_RESULT,
            fill=theme.TEXT
        )
