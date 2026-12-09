import tkinter as tk

from ui import theme
from ui.calc_panel import CalcPanel
from ui.plot_panel import PlotPanel


class App(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title(theme.WINDOW_TITLE)
        self.geometry(theme.WINDOW_SIZE)
        self.minsize(*theme.WINDOW_MIN_SIZE)
        self.configure(bg=theme.BG)

        self.columnconfigure(0, weight=2, uniform="panels")
        self.columnconfigure(1, weight=3, uniform="panels")
        self.rowconfigure(0, weight=1)

        self.calc_panel = CalcPanel(self)
        self.calc_panel.grid(row=0, column=0, sticky="nsew", padx=(theme.PADDING, theme.PADDING // 2), pady=theme.PADDING)

        self.plot_panel = PlotPanel(self)
        self.plot_panel.grid(row=0, column=1, sticky="nsew", padx=(theme.PADDING // 2, theme.PADDING), pady=theme.PADDING)

        self.bind("<Key>", self.calc_panel.on_key)
