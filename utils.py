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


def format_result(result, digits=6):
    if isinstance(result, Decimal):
        if result == 0:
            return "0"
        mantissa, exponent = f"{result:.{digits}E}".split("E")
        mantissa = mantissa.rstrip("0").rstrip(".")
        return f"{mantissa}E{exponent}"
    return str(result)
