import tkinter as tk

from ui import theme
from ui.widgets.shapes import rounded_rect


class RoundedButton(tk.Canvas):
    def __init__(self, parent, text, command=None, style="number", font=None, radius=18, width=60, height=44):
        super().__init__(parent, width=width, height=height, bg=parent["bg"], highlightthickness=0)
        self.text = text
        self.command = command
        self.font = font or theme.FONT_BUTTON
        self.radius = radius
        self.fill, self.fg = theme.BUTTON_STYLES[style]

        self.bind("<Configure>", lambda event: self.draw())
        self.bind("<ButtonRelease-1>", self.on_click) # use on click for validation and sending event to it

    def set_style(self, style):
        self.fill, self.fg = theme.BUTTON_STYLES[style]
        self.draw()

    def draw(self):
        self.delete("all")
        w, h = self.winfo_width(), self.winfo_height()
        rounded_rect(self, 1, 3, w - 1, h - 1, self.radius, theme.SHADOW)   # shadow (drawn first)
        rounded_rect(self, 1, 1, w - 1, h - 3, self.radius, self.fill)      # body
        self.create_text(w / 2, (h - 2) / 2, text=self.text, fill=self.fg, font=self.font)

    def on_click(self, event):
        inside = (
                0 <= event.x < self.winfo_width()
                and 0 <= event.y < self.winfo_height()
        )

        if inside and self.command:
            self.command()
