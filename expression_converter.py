from Stack import Stack
from utils import is_number, to_number

from constants import OPERATORS


class Converter:
    def convert(self, tokens):
        self.output = []
        self.operators = Stack()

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
                self.operators.pop()
            elif token == "neg":
                self.operators.push(token)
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

        return self.output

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
        if op == "neg":
            return 3
        if op == "^":
            return 4
        return 0


if __name__ == "__main__":
    conv = Converter()
    print(conv.convert(["neg","(","2","-","3",")"]))
