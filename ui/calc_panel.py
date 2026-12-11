import tkinter as tk

from engine.constants import FUNCTIONS, DEGREES, RADIANS, TIMES
from ui import theme
from ui.expression_input import ExpressionInput
from ui.widgets.display import Display
from ui.widgets.rounded_button import RoundedButton

NUMBER_ROWS = [
    ["7", "8", "9"],
    ["4", "5", "6"],
    ["1", "2", "3"],
    ["0", "."],
]

FUNCTION_ROWS = [
    ["sin", "cos", "tan", "(", ")", "⌫"],
    ["ln", "log", "√", "x²", "x³", "xʸ"],
    ["1/x", "x!", "%", "mod", "±", "C"],
]

KEY_MAP = {
    "Return": "=",
    "KP_Enter": "=",
    "BackSpace": "⌫",
    "Escape": "C",
}

FUNCTION_INSERT = {"π": "π", "e": "e", "(": "(", ")": ")", "x²": "^2", "x³": "^3", "xʸ": "^", "mod": "%", "√": "√(", "x!": "!"}

OPERATORS_BUTTONS = ["/", "×", "-", "+"]

KEYPAD_COLUMNS_NUMBER = 4
FUNCTION_COLUMNS_NUMBER = 6


class CalcPanel(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=theme.PANEL_BG)

        tk.Label(self, text="Calculator", font=theme.FONT_TITLE,
                 bg=theme.PANEL_BG, fg=theme.TEXT).pack(padx=theme.PADDING, pady=theme.PADDING, anchor="w")

        self.input = ExpressionInput()   # owns the expression and the typing rules

        self.display = Display(self)
        self.display.pack(fill="x", padx=theme.PADDING, pady=(0, theme.PADDING))

        self.build_modes()
        self.build_functions()

        keypad = tk.Frame(self, bg=theme.PANEL_BG)
        keypad.pack(fill="x", padx=theme.PADDING)
        for column in range(KEYPAD_COLUMNS_NUMBER):
            keypad.columnconfigure(column, weight=1, uniform="keys")
        self.build_numbers(keypad)
        self.build_operators(keypad)
        self.build_equals(keypad)
        self.refresh()

    def build_numbers(self, keypad):
        for row, texts in enumerate(NUMBER_ROWS):
            for column, text in enumerate(texts):
                button = RoundedButton(keypad, text, command=lambda t=text: self.press(t), style="number")
                button.grid(row=row, column=column, padx=3, pady=4, sticky="ew")

    def build_operators(self, keypad):
        for row, text in enumerate(OPERATORS_BUTTONS):
            button = RoundedButton(keypad, text, command=lambda t=text: self.press(t), style="operator")
            button.grid(row=row, column=3, padx=3, pady=4, sticky="ew")

    def build_equals(self, keypad):
        button = RoundedButton(keypad, "=", command=self.on_equals, style="equals")
        button.grid(row=3, column=2, padx=3, pady=4, sticky="ew")   # the empty spot next to "."

    def build_modes(self):
        modes_frame = tk.Frame(self, bg=theme.PANEL_BG)
        modes_frame.pack(fill="x", padx=theme.PADDING)
        for column in range(FUNCTION_COLUMNS_NUMBER):
            modes_frame.columnconfigure(column, weight=1, uniform="modes")
        self.mode_buttons = {}
        for column, label in enumerate((DEGREES, RADIANS)):
            self.mode_buttons[label] = self.add_pill(modes_frame, label, column, lambda mode=label: self.on_mode(mode))
        for column, label in ((3, "e"), (4, "π"), (5, "Ans")):
            self.add_pill(modes_frame, label, column, lambda key=label: self.on_function(key))

    @staticmethod
    def add_pill(frame, label, column, command):
        button = RoundedButton(frame, label, command=command, style="function", radius=22)
        button.grid(row=0, column=column, padx=3, pady=4, sticky="ew")
        return button

    def build_functions(self):
        functions_frame = tk.Frame(self, bg=theme.PANEL_BG)
        functions_frame.pack(fill="x", padx=theme.PADDING)
        for column in range(FUNCTION_COLUMNS_NUMBER):
            functions_frame.columnconfigure(column, weight=1, uniform="functions")
        for row, labels in enumerate(FUNCTION_ROWS):
            for column, label in enumerate(labels):
                style = "clear" if label == "C" else "function"
                button = RoundedButton(functions_frame, label, command=lambda function_label=label: self.on_function(function_label), style=style)
                button.grid(row=row, column=column, padx=3, pady=4, sticky="ew")

    def on_function(self, label):
        if label == "C":
            self.input.clear()
            self.refresh()
        elif label == "⌫":
            self.input.backspace()
            self.refresh()
        elif label == "±":
            self.input.negate()
            self.refresh()
        elif label == "%":
            self.input.percent()
            self.refresh()
        elif label == "1/x":
            self.input.one_over()
            self.refresh()
        elif label == "Ans":
            self.input.add_answer()
            self.refresh()
        elif label in FUNCTIONS:
            self.press(label + "(")
        elif label in FUNCTION_INSERT:
            self.press(FUNCTION_INSERT[label])

    def on_mode(self, mode):
        self.input.set_degrees(mode == DEGREES)
        self.refresh()

    def on_equals(self):
        self.input.equals()
        self.refresh()

    def press(self, text):
        self.input.add(text)
        self.refresh()

    def on_key(self, event):
        if event.keysym in KEY_MAP:
            label = KEY_MAP[event.keysym]
            if label == "=":
                self.on_equals()
            else:
                self.on_function(label)
        elif event.char == "*":
            self.press(TIMES)
        elif event.char and event.char in "0123456789.+-/^%()!":
            self.press(event.char)

    def refresh(self):
        self.display.set_expression(self.input.text)
        self.display.set_result(self.input.result)
        active = DEGREES if self.input.degrees else RADIANS
        for mode, button in self.mode_buttons.items():
            button.set_style("equals" if mode == active else "function")
