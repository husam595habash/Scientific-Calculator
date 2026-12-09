import math
from enum import Enum
from operator import add, sub, mul, truediv, mod, pow


class Operator(Enum):
    # symbol, precedence, what it calculates
    ADD = ("+", 1, add)
    SUB = ("-", 1, sub)
    MUL = ("*", 2, mul)
    DIV = ("/", 2, truediv)
    MOD = ("%", 2, mod)
    POW = ("^", 4, pow)

    def __init__(self, symbol, precedence, apply):
        self.symbol = symbol
        self.precedence = precedence
        self.apply = apply


class Unary(Enum):
    # symbol, precedence
    NEG = ("neg", 3)
    SQRT = ("√", 3)
    FACTORIAL = ("!", 5)

    def __init__(self, symbol, precedence):
        self.symbol = symbol
        self.precedence = precedence


class Function(Enum):
    # symbol, math function, takes an angle, needs a number above 0
    SIN = ("sin", math.sin, True, False)
    COS = ("cos", math.cos, True, False)
    TAN = ("tan", math.tan, True, False)
    LN = ("ln", math.log, False, True)
    LOG = ("log", math.log10, False, True)

    def __init__(self, symbol, apply, takes_angle, positive_only):
        self.symbol = symbol
        self.apply = apply
        self.takes_angle = takes_angle
        self.positive_only = positive_only


def find(enum, symbol):
    for member in enum:
        if member.symbol == symbol:
            return member
    return None
