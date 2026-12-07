from Stack import Stack
from utils import is_number, to_number


class Evaluator:
    OPERATORS = ("+", "-", "*", "/", "%", "^")
    def evalute(self, postfix ):
        stack = Stack()

        tokens = postfix.split()
        for token in tokens:
            if is_number(token):
                stack.push(to_number(token))
            elif token in self.OPERATORS:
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



    def apply(self, operator, a, b):
        if operator == "+":
            return a + b
        elif operator == "-":
            return a - b
        elif operator == "*":
            return a * b
        elif operator == "/":
            if b == 0:
                raise ValueError(f"Division by zero for '{operator}'")
            result = a / b
            return int(result) if result.is_integer() else result
        elif operator == "%":
            if b == 0:
                raise ValueError(f"Division by zero for '{operator}'")
            return a % b
        elif operator == "^":
            try:
                result = a ** b
            except ZeroDivisionError:
                raise ValueError("Division by zero")
            except OverflowError:
                raise ValueError("Result is too large")
            return result


if __name__ == "__main__":
    evaluator = Evaluator()
    print(evaluator.evalute("1 2"))