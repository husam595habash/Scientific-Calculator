# Scientific Calculator

A desktop scientific calculator with a function plotter, built with
Python and Tkinter.

## Features

- Basic math: add, subtract, multiply, divide, percent, power
- Functions: sin, cos, tan, ln, log, square root, factorial, 1/x
- DEG / RAD mode, π and e constants, and "Ans" to reuse the last result
- Plot one or more functions (like `sin(x)` or `x^2`) on a graph
- Zoom in / zoom out, pan by dragging, and reset the view
- Keyboard support for typing expressions

## Screenshots

**Calculator**

![Calculator screenshot](docs/images/calculator.png)

**Function Plotter**

![Plotter screenshot](docs/images/plotter.png)

## Requirements

- Python 3
- matplotlib

Install with:

```
pip install matplotlib
```

## How to Run

```
python main.py
```

## Project Structure

```
main.py            # starts the app
engine/            # the calculator logic (tokenizer, evaluator, plotter)
ui/                # the Tkinter windows, panels, and widgets
```

## How It Works

The calculator reads what you type as text, breaks it into tokens
(numbers, operators, functions), converts it into a form that is easy
to calculate, and then works out the answer step by step. The plotter
uses the same engine to calculate many points for a function and draws
them as a line on a graph.
