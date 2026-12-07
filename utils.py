import math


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
