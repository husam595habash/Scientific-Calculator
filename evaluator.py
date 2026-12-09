
import math
from decimal import Decimal, getcontext, MAX_EMAX, MIN_EMIN
from operator import add, sub, mul, truediv, mod, pow
from Stack import Stack
from constants import OPERATORS, FUNCTIONS

DECIMAL_PRECISION = 15 # digits kept in a decimal result
MAX_FACTORIAL = 170 # 171 doesn't fit in float
LAST_EXACT_FACTORIAL = 20 # bigger factorials are shown in exponent form
MAX_FLOAT_POWER_DIGITS = 300 # a power with more digits than this is calculated as a decimal
UNARY_OPERATORS = ("neg", "!", "√")
OPS = {"+": add,
       "-": sub,
       "*": mul,
       "/": truediv,
       "%": mod,
       "^": pow}
ANGLE_FUNCTIONS = ("sin", "cos", "tan")
TRIG_DECIMALS = 12 # sin(180) gives 1.2e-16 without rounding
MATH_FUNCTIONS = {"sin": math.sin, "cos": math.cos, "tan": math.tan, "log": math.log10, "ln": math.log}

class Evaluator:

    def __init__(self, degrees=True):
        self.degrees = degrees
        context = getcontext()
        context.prec = DECIMAL_PRECISION
        context.Emax = MAX_EMAX
        context.Emin = MIN_EMIN

    def evaluate(self, postfix):
        stack = Stack()
        for token in postfix:
            if isinstance(token, (int, float)):
                stack.push(token)
            elif token in UNARY_OPERATORS + FUNCTIONS:
                self.require_operand(stack, 1, token)
                stack.push(self.apply_unary(token, stack.pop()))
            elif token in OPERATORS:
                self.require_operand(stack, 2, token)
                right_operand = stack.pop()
                left_operand = stack.pop()
                stack.push(self.apply(token, left_operand, right_operand))
            else:
                raise ValueError(f"Unknown operator '{token}'")

        if stack.size() != 1:
            raise ValueError("Invalid expression")
        return stack.pop()


    @staticmethod
    def require_operand(stack, count, token):
        if stack.size() < count:
            raise ValueError(f"Missing operand for '{token}'")

    def apply_unary(self, token, value):
        if token == "neg":
            return -value
        elif token == "!":
            return self.factorial(value)
        elif token in FUNCTIONS:
            return self.apply_function(token, value)
        return self.square_root(value)

    def apply_function(self, token, value):
        if token in ("ln", "log") and value <= 0:
            raise ValueError(f"'{token}' needs a number above 0")
        if token in ANGLE_FUNCTIONS and self.degrees:
            if token == "tan" and value % 180 == 90:
                raise ValueError("tan is undefined for this angle")
            value = math.radians(value)
        try:
            result = MATH_FUNCTIONS[token](value)
        except (OverflowError, ValueError):
            raise ValueError("Result is too large")
        if token in ANGLE_FUNCTIONS:
            return round(result, TRIG_DECIMALS)
        return result

    def factorial(self, value):
        if isinstance(value, Decimal) or value < 0 or value != int(value):
            raise ValueError(f"Factorial needs a whole number from 0 to {MAX_FACTORIAL}")
        if value > MAX_FACTORIAL:
            raise ValueError("Factorial is too large")   # 171! does not fit in a float
        result = math.factorial(int(value))
        return result if value <= LAST_EXACT_FACTORIAL else float(result)   # big numbers are shown in exponent form

    def square_root(self, value):
        if value < 0:
            raise ValueError("Square root of a negative number")
        if isinstance(value, Decimal):
            return value.sqrt()   # huge results are Decimals: math.sqrt would overflow
        try:
            return math.sqrt(value)
        except OverflowError:   # integer too big for a float
            return Decimal(value).sqrt()

    def apply(self, operator, left_operand, right_operand):
        self.check_operands(operator, left_operand, right_operand)

        if self.needs_decimal(operator, left_operand, right_operand):
            return self.apply_as_decimal(operator, left_operand, right_operand)
        result = OPS[operator](left_operand, right_operand)
        return result


    @staticmethod
    def needs_decimal(operator, left_operand, right_operand):
        if isinstance(left_operand, Decimal) or isinstance(right_operand, Decimal):
            return True
        if operator != "^" or left_operand == 0:
            return False

        return abs(right_operand * math.log10(abs(left_operand))) > MAX_FLOAT_POWER_DIGITS


    @staticmethod
    def apply_as_decimal(operator, left_operand, right_operand):
        try:
            return OPS[operator](Decimal(str(left_operand)), Decimal(str(right_operand)))
        except ArithmeticError: raise ValueError("Result is too large")


    @staticmethod
    def check_operands(operator, left_operand, right_operand):
        divides_by_zero = operator in ("/", "%") and right_operand == 0
        zero_to_negative_power = operator == "^" and left_operand == 0 and right_operand < 0   # 0^-2 = 1/(0^2)
        negative_base_with_fractional = operator == "^" and left_operand < 0 and right_operand != int(right_operand)   # √(-8)
        if divides_by_zero or zero_to_negative_power:
            raise ValueError(f"Division by zero for '{operator}'")
        if negative_base_with_fractional:
            raise ValueError("Negative base with fractional exponent")



if __name__ == "__main__":
    evaluator = Evaluator()
    print(evaluator.evaluate([999999, 10, "/"]))