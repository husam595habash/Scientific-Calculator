import math
from decimal import Decimal


def is_number(token):
    try:
        return math.isfinite(float(token))
    except ValueError:
        return False


def to_number(token):
    try:
        return int(token)
    except ValueError:
        return float(token)


def format_result(result, digits=2):
    if isinstance(result, Decimal):
        if result == 0:
            return "0"
        if -5 < result.adjusted() < 16:
            return f"{result.normalize():f}"   # small enough to show as a normal number
        mantissa, exponent = f"{result:.{digits}E}".split("E")
        mantissa = mantissa.rstrip("0").rstrip(".")
        return f"{mantissa}E{exponent}"
    if isinstance(result, float):
        if result == 0:
            return "0"   # also for -0.0
        text = f"{result:.10g}"   # 10 significant digits
        if "e" in text:
            mantissa, exponent = text.split("e")
            return f"{mantissa}E{int(exponent):+d}"   # 1.5e+16 -> 1.5E+16
        return text
    return str(result)
