from decimal import Decimal


def is_number(token):
    try:
        float(token)
    except ValueError:
        return False
    return True


def to_number(token):
    try:
        return int(token)
    except ValueError:
        return float(token)


def format_result(result, digits=2):
    if result == 0:
        return "0"

    if isinstance(result, int) and len(str(abs(result))) > 16:
        result = Decimal(result) 

    if isinstance(result, Decimal):
        if -5 < result.adjusted() < 16:
            return f"{result.normalize()}"   # show as a normal number
        mantissa, exponent = f"{result:.{digits}E}".split("E")
        return f"{mantissa.rstrip('0').rstrip('.')}E{exponent}"

    if isinstance(result, float):
        text = f"{result:.10g}"   # 10 significant digits
        if "e" in text:
            mantissa, exponent = text.split("e")
            return f"{mantissa}E{int(exponent):+d}"   # 1.5e+16 -> 1.5E+16
        return text

    return str(result)
