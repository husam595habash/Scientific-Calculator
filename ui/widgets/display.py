import tkinter as tk
from tkinter import font as tkfont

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
        rounded_rect(self, 0, 0, w, h, self.radius, theme.DISPLAY_BG)  # draw the shape
        max_width = w - 32   # keep 16 pixels free on each side
        expression = self.cut(self.expression, theme.FONT_EXPRESSION, max_width, keep="end")
        self.create_text(w - 16, 32, text=expression, anchor="e", font=theme.FONT_EXPRESSION, fill=theme.TEXT_MUTED)
        result = self.cut(self.result, theme.FONT_RESULT, max_width, keep="start")
        self.create_text(w - 16, h - 38, text=result, anchor="e", font=theme.FONT_RESULT, fill=theme.TEXT)

    def cut(self, text, font, max_width, keep):

        font = tkfont.Font(font=font)
        if font.measure(text) <= max_width:  # font.measure(text) calculate text's width in pixels
            return text
        while len(text) > 1:
            text = text[1:] if keep == "end" else text[:-1]
            shown = "…" + text if keep == "end" else text + "…"
            if font.measure(shown) <= max_width:
                return shown
        return text
