import math

from .enums import Operator, Function

TIMES = "×"   # what the user sees on the display; the engine reads "*"
DEGREES = "DEG"
RADIANS = "RAD"
CONSTANTS = {"π": math.pi, "e": math.e}
VARIABLE = "x"

# the typing rules of the UI work with plain characters, not enum members
OPERATORS = tuple(op.symbol for op in Operator)
FUNCTIONS = tuple(function.symbol for function in Function)
