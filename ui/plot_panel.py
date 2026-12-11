import tkinter as tk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.ticker import MultipleLocator

from ui import theme
from ui.widgets.rounded_button import RoundedButton
from ui.widgets.function_row import FunctionRow
from engine.plotter import sample


class PlotPanel(tk.Frame):
    SAMPLE_POINTS = 50  # points sampled across the window - enough to stay smooth at any zoom
    SAMPLE_MARGIN = 1.5  # sample beyond each side of the view to allow short pans without recalculation
    X_RANGE = (-5.0, 5.0)  # fixed default view - the axes do NOT rescale when functions are added
    Y_RANGE = (-5.0, 5.0)  # only Zoom / pan / Reset View change the view
    MIN_RADIUS = 0.5  # Zoom In cannot go close
    MAX_RADIUS = 50.0  # Zoom Out cannot go wider
    MAX_FUNCTIONS = 10  # longest function list the panel allows

    def __init__(self, parent):
        super().__init__(parent, bg=theme.PANEL_BG)
        self.rows = []
        self.next_color = 0
        self.rows_frame = None
        self.figure = None
        self.axes = None
        self.canvas = None
        self._pan_start = None
        self._sampled_x_range = None
        self._line_by_row = {}

        self.view = self.default_view()  # [x_min, x_max, y_min, y_max]

        tk.Label(
            self,
            text="Function Plotter",
            font=theme.FONT_TITLE,
            bg=theme.PANEL_BG,
            fg=theme.TEXT,
        ).pack(padx=theme.PADDING, pady=(theme.PADDING, 8), anchor="w")

        body = tk.Frame(self, bg=theme.PANEL_BG)
        body.pack(fill="both", expand=True, padx=theme.PADDING, pady=(0, theme.PADDING))
        body.columnconfigure(0, weight=0, minsize=220)
        body.columnconfigure(1, weight=1)
        body.rowconfigure(0, weight=1)

        self.build_list_panel(body)
        self.build_graph_panel(body)

        self.draw()

    def build_list_panel(self, body):
        list_panel = tk.Frame(body, bg=theme.PANEL_BG)
        list_panel.grid(row=0, column=0, sticky="nsew", padx=(0, theme.PADDING))

        tk.Label(
            list_panel,
            text="Functions",
            font=(theme.FONT_FAMILY, 12, "bold"),
            bg=theme.PANEL_BG,
            fg=theme.TEXT,
        ).pack(anchor="w", pady=(0, 6))

        self.rows_frame = tk.Frame(list_panel, bg=theme.PANEL_BG)
        self.rows_frame.pack(fill="both", expand=True)

        self.add_row()

        RoundedButton(
            list_panel,
            "+ Add Function",
            command=self.add_row,
            style="function",
            width=190,
        ).pack(anchor="w", pady=(8, 0))

    def build_graph_panel(self, body):
        graph_panel = tk.Frame(body, bg=theme.PANEL_BG)
        graph_panel.grid(row=0, column=1, sticky="nsew")

        toolbar = tk.Frame(graph_panel, bg=theme.PANEL_BG)
        toolbar.pack(fill="x", pady=(0, 6))
        tools = [
            ("Plot", self.draw, "equals", 70),
            ("Zoom In", lambda: self.zoom(0.8), "function", 105),
            ("Zoom Out", lambda: self.zoom(1.25), "function", 120),
            ("Reset View", self.reset_view, "function", 150),
            ("Clear", self.clear, "clear", 80),
        ]
        for index, (label, command, style, width) in enumerate(tools):
            left_pad = 0 if index == 0 else 6
            RoundedButton(
                toolbar, label, command=command, style=style, width=width
            ).pack(side="left", padx=(left_pad, 0))

        self.figure = Figure(figsize=(8, 6), dpi=100)
        self.axes = self.figure.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(self.figure, master=graph_panel)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

        self.canvas.mpl_connect("button_press_event", self.on_pan_start)
        self.canvas.mpl_connect("motion_notify_event", self.on_pan_drag)
        self.canvas.mpl_connect("button_release_event", self.on_pan_end)

    def add_row(self):
        if len(self.rows) >= self.MAX_FUNCTIONS:
            return  # Already at the limit; ignore the click.
        color = theme.PLOT_COLORS[self.next_color % len(theme.PLOT_COLORS)]
        self.next_color += 1
        row = FunctionRow(
            self.rows_frame,
            color,
            on_remove=self.remove_row,
            on_submit=self.draw,
        )
        row.pack(fill="x", pady=2)
        self.rows.append(row)

    def remove_row(self, row):
        if len(self.rows) <= 1:
            row.clear()  # Keep at least one row, just clear it instead of removing it.
            return
        self.rows.remove(row)
        row.destroy()
        self.draw()

    def style_axes(self):
        self.axes.xaxis.set_major_locator(MultipleLocator(1))
        self.axes.yaxis.set_major_locator(MultipleLocator(1))
        self.axes.grid(True, which="major", color=theme.PLOT_GRID_MAJOR, linewidth=0.6)
        self.axes.axhline(0, color=theme.PLOT_AXIS_LINE, linewidth=1.3)
        self.axes.axvline(0, color=theme.PLOT_AXIS_LINE, linewidth=1.3)

    def apply_view_limits(self):
        x_min, x_max, y_min, y_max = self.view
        self.axes.set_xlim(x_min, x_max)
        self.axes.set_ylim(y_min, y_max)

    def _sample_range(self):
        x_min, x_max, _, _ = self.view
        span = x_max - x_min
        sample_min = x_min - span * self.SAMPLE_MARGIN
        sample_max = x_max + span * self.SAMPLE_MARGIN
        sample_points = max(self.SAMPLE_POINTS, int(self.SAMPLE_POINTS * (1 + 2 * self.SAMPLE_MARGIN)))
        return sample_min, sample_max, sample_points

    def draw(self):
        sample_min, sample_max, sample_points = self._sample_range()

        self.axes.clear()
        self._line_by_row.clear()
        self.style_axes()

        for row in self.rows:
            expression = row.get_expression()
            if not expression:
                continue
            xs, ys = sample(
                expression,
                sample_min,
                sample_max,
                sample_points,
                degrees=False,
            )
            (line,) = self.axes.plot(
                xs, ys, color=row.color, label=expression, linewidth=2.2
            )
            self._line_by_row[row] = (line, expression)

        self._sampled_x_range = (sample_min, sample_max)
        self.apply_view_limits()
        self.canvas.draw()

    def _refresh_curves_if_needed(self):
        x_min, x_max, _, _ = self.view
        if self._sampled_x_range is not None:
            cached_min, cached_max = self._sampled_x_range
            if cached_min <= x_min and x_max <= cached_max:
                return

        sample_min, sample_max, sample_points = self._sample_range()
        for row in self.rows:
            expression = row.get_expression()
            if not expression:
                continue
            xs, ys = sample(
                expression,
                sample_min,
                sample_max,
                sample_points,
                degrees=False,
            )
            line_info = self._line_by_row.get(row)
            if line_info is None or line_info[1] != expression:
                self.draw()
                return
            line_info[0].set_data(xs, ys)

        self._sampled_x_range = (sample_min, sample_max)
        self.apply_view_limits()
        self.canvas.draw_idle()

    def zoom(self, factor):
        x_min, x_max, y_min, y_max = self.view
        x_center = (x_min + x_max) / 2
        y_center = (y_min + y_max) / 2
        x_radius = min(max((x_max - x_min) / 2 * factor, self.MIN_RADIUS), self.MAX_RADIUS)
        y_radius = min(max((y_max - y_min) / 2 * factor, self.MIN_RADIUS), self.MAX_RADIUS)
        self.view = [
            x_center - x_radius,
            x_center + x_radius,
            y_center - y_radius,
            y_center + y_radius,
        ]
        self.draw()

    def default_view(self):
        return [*self.X_RANGE, *self.Y_RANGE]

    def reset_view(self):
        self._pan_start = None
        self.view = self.default_view()
        self.draw()

    def clear(self):
        for row in self.rows[1:]:
            row.destroy()
        self.rows = self.rows[:1]
        self.rows[0].clear()
        self.reset_view()

    def on_pan_start(self, event):
        if event.button != 1 or event.inaxes is not self.axes:
            self._pan_start = None
            return

        x_min, x_max, y_min, y_max = self.view
        bbox = self.axes.bbox


        self._pan_start = {
            "pixel": (event.x, event.y),
            "view": (x_min, x_max, y_min, y_max),
            "bbox": (bbox.width, bbox.height),
        }

    def on_pan_drag(self, event):
        if self._pan_start is None or event.button != 1:
            return

        start_x, start_y = self._pan_start["pixel"]
        x_min, x_max, y_min, y_max = self._pan_start["view"]
        pixel_width, pixel_height = self._pan_start["bbox"]


        delta_x = event.x - start_x
        delta_y = event.y - start_y
        x_shift = -(delta_x / pixel_width) * (x_max - x_min)
        y_shift = -(delta_y / pixel_height) * (y_max - y_min)

        self.view = [
            x_min + x_shift,
            x_max + x_shift,
            y_min + y_shift,
            y_max + y_shift,
        ]
        self.apply_view_limits()
        self.canvas.draw_idle()

    def on_pan_end(self, event):
        if self._pan_start is None:
            return
        self._pan_start = None
        self._refresh_curves_if_needed()

