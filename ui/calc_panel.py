import tkinter as tk

from ui import theme
from ui.widgets.rounded_button import RoundedButton

NUMBER_ROWS = [
    ["7", "8", "9"],
    ["4", "5", "6"],
    ["1", "2", "3"],
    ["0", "."],
]


class CalcPanel(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=theme.PANEL_BG)

        tk.Label(self, text="Calculator", font=theme.FONT_TITLE,
                 bg=theme.PANEL_BG, fg=theme.TEXT).pack(padx=theme.PADDING, pady=theme.PADDING, anchor="w")

        self.build_numbers()

    def build_numbers(self):
        keypad = tk.Frame(self, bg=theme.PANEL_BG)
        keypad.pack(padx=theme.PADDING, anchor="w")
        for row, texts in enumerate(NUMBER_ROWS):
            for column, text in enumerate(texts):
                button = RoundedButton(keypad, text, command=lambda t=text: self.on_button(t), style="number")
                button.grid(row=row, column=column, padx=3, pady=4)

    def on_button(self, text):
        print("clicked", text)   # later: add the text to the expression
