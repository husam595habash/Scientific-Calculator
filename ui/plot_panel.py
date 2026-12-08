import tkinter as tk

from ui import theme


class PlotPanel(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=theme.PANEL_BG)

        tk.Label(self, text="Function Plotter", font=theme.FONT_TITLE,
                 bg=theme.PANEL_BG, fg=theme.TEXT).pack(padx=theme.PADDING, pady=theme.PADDING, anchor="w")
