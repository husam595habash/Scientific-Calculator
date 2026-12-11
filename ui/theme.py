# Colors, fonts and sizes used by the whole UI.
WINDOW_TITLE = "Scientific Calculator"
WINDOW_SIZE = "1700x850"
WINDOW_MIN_SIZE = (1400, 750)

# colors
BG = "#F3F5F6"
PANEL_BG = "#FFFFFF"
GREEN_DARK = "#1B5E4A"
GREEN_LIGHT = "#D6EBE3"
TEXT = "#1F2A30"
TEXT_MUTED = "#6B7780"
SHADOW = "#CBD2D6"
DISPLAY_BG = "#F3F5F6"

# fonts
FONT_FAMILY = "Helvetica"
FONT_TITLE = (FONT_FAMILY, 20, "bold")
FONT_SUBTITLE = (FONT_FAMILY, 12)
FONT_BUTTON = (FONT_FAMILY, 18, "bold")
FONT_EXPRESSION = (FONT_FAMILY, 14)
FONT_RESULT = (FONT_FAMILY, 32, "bold")

# spacing
PADDING = 16

# (background, text)
BUTTON_STYLES = {
    "number":   ("#FFFFFF", "#1F2A30"),
    "function": ("#E6EAEC", "#1F2A30"),
    "operator": ("#D6EBE3", "#1B5E4A"),
    "equals":   ("#1B5E4A", "#FFFFFF"),
    "clear":    ("#FADADA", "#C0392B"),
    "toggle":   ("#E6EAEC", "#1F2A30"),
}

PLOT_COLORS = ["#1B5E4A", "#C0392B", "#2E86DE", "#E1B12C", "#8E44AD", "#16A085"]

# plot grid + axis lines
PLOT_GRID_MAJOR = "#D5D5D5"
PLOT_AXIS_LINE = "#3A3A3A"
