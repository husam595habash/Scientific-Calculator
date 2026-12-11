import tkinter as tk

from ui import theme


class FunctionRow(tk.Frame):
    def __init__(self, parent, color, on_remove, on_submit=None):
        super().__init__(parent, bg=theme.PANEL_BG)
        self.color = color
        self.on_remove = on_remove

        swatch = tk.Canvas(self, width=14, height=14, bg=theme.PANEL_BG, highlightthickness=0)
        swatch.create_oval(1, 1, 13, 13, fill=color, outline="")
        swatch.pack(side="left", padx=(0, 6))

        tk.Label(self, text="f(x) =", font=theme.FONT_SUBTITLE,
                 bg=theme.PANEL_BG, fg=theme.TEXT).pack(side="left")

        self.entry = tk.Entry(
            self,
            font=theme.FONT_SUBTITLE,
            bg=theme.DISPLAY_BG,
            fg=theme.TEXT,
            insertbackground=theme.TEXT,
            relief="flat",
            highlightthickness=1,
            highlightbackground=theme.SHADOW,
            highlightcolor=theme.GREEN_DARK,
        )
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 6), ipady=6)
        if on_submit:
            self.entry.bind("<Return>", lambda event: on_submit())

        tk.Button(self, text="×", command=lambda: self.on_remove(self), relief="flat",
                  bg=theme.PANEL_BG, fg=theme.TEXT_MUTED, font=theme.FONT_SUBTITLE) \
            .pack(side="left")

    def get_expression(self):
        return self.entry.get().strip()

    def clear(self):
        self.entry.delete(0, tk.END)
