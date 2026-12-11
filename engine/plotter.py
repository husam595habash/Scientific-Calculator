import math

import numpy as np

from .tokenizer import Tokenizer
from .expression_converter import Converter
from .evaluator import Evaluator


def sample(expression, start, end, points, degrees=True):
    tokens = Tokenizer().tokenize(expression)
    postfix = Converter().convert(tokens)
    evaluator = Evaluator(degrees)

    xs = np.linspace(start, end, points)
    ys = []
    for x in xs:
        try:
            value = float(evaluator.evaluate(postfix, x=x))
        except (ValueError, ArithmeticError, OverflowError):
            value = None   # undefined here  (1/0, log of a negative, tan at 90 degrees)
        if value is not None and not math.isfinite(value):
            value = None
        ys.append(value)

    return break_asymptotes(xs, ys)


def break_asymptotes(xs, ys):
    new_xs, new_ys = [], []
    for i in range(len(ys)):
        new_xs.append(xs[i])
        new_ys.append(ys[i])
        if 0 < i and i + 2 < len(ys):
            a, b, c, d = ys[i - 1], ys[i], ys[i + 1], ys[i + 2]
            if None not in (a, b, c, d) and b * c < 0 and abs(b) > abs(a) and abs(c) > abs(d):
                new_xs.append((xs[i] + xs[i + 1]) / 2)
                new_ys.append(float("nan"))   # the gap - don't connect across it
    return new_xs, new_ys



