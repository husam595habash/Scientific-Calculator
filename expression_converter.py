from Stack import Stack
from utils import is_number, to_number

OPERATORS = ("+", "-", "*", "/", "%", "^")


class Converter:
    def __init__(self, debug=False):
        self.debug = debug



    def convert(self, expression):
        self.output = []
        self.operators = Stack()

        print("expression = ", expression)
        tokens = expression.split()
        print("tokens = ", tokens)

        for token in tokens:
            print("token", token)

            if is_number(token):
                self.output.append(to_number(token))
            elif token == "(":
                self.operators.push(token)
            elif token == ")":
                while not self.operators.is_empty() and self.operators.peek() != "(":
                    self.output.append(self.operators.pop())
                if self.operators.is_empty():
                    raise ValueError("Mismatched parentheses: missing '('")
                self.operators.pop()  # discard the "("
            elif token in OPERATORS:
                while not self.operators.is_empty() and self.should_pop(self.operators.peek(), token):
                    self.output.append(self.operators.pop())
                self.operators.push(token)
            else:
                raise ValueError(f"Unknown token: '{token}'")

            print("output", self.output)
            print("operator stack", self.operators)

        while not self.operators.is_empty():
            top = self.operators.pop()
            if top == "(":
                raise ValueError("Mismatched parentheses: missing ')'")
            self.output.append(top)

        return " ".join(map(str, self.output))

    def should_pop(self, top, token):
        top_precedence = self.get_precedence(top)
        token_precedence = self.get_precedence(token)
        if token == "^":
            return top_precedence > token_precedence
        return top_precedence >= token_precedence

    def get_precedence(self, op):
        if op in ("+", "-"):
            return 1
        if op in ("*", "/", "%"):
            return 2
        if op == "^":
            return 3
        return 0


if __name__ == "__main__":
    conv = Converter(debug=True)
    print(conv.convert("1 2"))
