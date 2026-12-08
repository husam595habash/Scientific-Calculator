import tkinter as tk

from ui import theme


class RoundedButton(tk.Canvas):
    def __init__(self, parent, text, command=None, style="number", font=None, radius=18):
        super().__init__(parent, width=60, height=44, bg=parent["bg"], highlightthickness=0)
        self.text = text
        self.command = command
        self.font = font or theme.FONT_BUTTON
        self.radius = radius
        self.fill, self.fg = theme.BUTTON_STYLES[style]

        self.bind("<Configure>", lambda event: self.draw())   # redraw when the size changes
        self.bind("<ButtonRelease-1>", self.on_click)

    def rounded_rect(self, x1, y1, x2, y2, color):
        r = self.radius
        points = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
                  x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
        self.create_polygon(points, smooth=True, fill=color, outline="")

    def draw(self):
        self.delete("all")
        w, h = self.winfo_width(), self.winfo_height()
        self.rounded_rect(1, 3, w - 1, h - 1, theme.SHADOW)   # shadow (drawn first)
        self.rounded_rect(1, 1, w - 1, h - 3, self.fill)      # body
        self.create_text(w / 2, (h - 2) / 2, text=self.text, fill=self.fg, font=self.font)

    def on_click(self, event):
        inside = 0 <= event.x < self.winfo_width() and 0 <= event.y < self.winfo_height()
        if inside and self.command:
            self.command()
