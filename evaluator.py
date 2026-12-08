import math
from decimal import Decimal, getcontext, MAX_EMAX, MIN_EMIN
from operator import add, sub, mul, truediv, mod, pow
from Stack import Stack
from constants import OPERATORS

getcontext().prec = 15
getcontext().Emax = MAX_EMAX
getcontext().Emin = MIN_EMIN
OPS = {"+": add, "-": sub, "*": mul, "/": truediv, "%": mod, "^": pow}


class Evaluator:
    def evaluate(self, postfix):
        stack = Stack()
        for token in postfix:
            if isinstance(token, (int, float)):
                stack.push(token)
            elif token == "neg":
                if stack.size() < 1:
                    raise ValueError("Missing operand for '-'")
                stack.push(-stack.pop())
            elif token == "!":
                if stack.size() < 1:
                    raise ValueError("Missing operand for '!'")
                stack.push(self.factorial(stack.pop()))
            elif token == "√":
                if stack.size() < 1:
                    raise ValueError("Missing operand for '√'")
                stack.push(self.square_root(stack.pop()))
            elif token in OPERATORS:
                if stack.size() < 2:
                    raise ValueError(f"Missing operand for '{token}'")
                b = stack.pop()
                a = stack.pop()
                stack.push(self.apply(token, a, b))
            else:
                raise ValueError(f"Unknown operator '{token}'")

        if stack.size() != 1:
            raise ValueError("Invalid expression")
        return stack.pop()

    def factorial(self, value):
        if isinstance(value, Decimal) or value < 0 or value != int(value):
            raise ValueError("Factorial needs a whole number from 0 to 170")
        if value > 170:
            raise ValueError("Factorial is too large")   # 171! does not fit in a float
        result = math.factorial(int(value))
        return result if value <= 20 else float(result)   # big ones are shown in exponent form

    def square_root(self, value):
        if value < 0:
            raise ValueError("Square root of a negative number")
        if isinstance(value, Decimal):
            return value.sqrt()   # huge results are Decimals: math.sqrt would overflow
        try:
            return math.sqrt(value)
        except OverflowError:   # integer too big for a float
            return Decimal(value).sqrt()

    def apply(self, operator, a, b):
        if (operator in ("/", "%") and b == 0) or (operator == "^" and a == 0 and b < 0):
            raise ValueError(f"Division by zero for '{operator}'")
        if operator == "^" and a < 0 and b != int(b):
            raise ValueError("Negative base with fractional exponent")

        too_big = (isinstance(a, Decimal) or isinstance(b, Decimal)
                   or (operator == "^" and a != 0 and abs(b * math.log10(abs(a))) > 300))
        if too_big:
            try:
                return OPS[operator](Decimal(str(a)), Decimal(str(b)))
            except ArithmeticError:  # Overflow, InvalidOperation
                raise ValueError("Result is too large")

        result = OPS[operator](a, b)
        if operator == "/" and result.is_integer():
            return int(result)
        return result


if __name__ == "__main__":
    evaluator = Evaluator()
    print(evaluator.evaluate([999999, 999, "^"]))