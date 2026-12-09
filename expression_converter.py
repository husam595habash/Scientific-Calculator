from Stack import Stack
from utils import is_number, to_number

from constants import OPERATORS, FUNCTIONS


class Converter:
    PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2, "%": 2, "neg": 3, "√": 3, "^": 4}

    def convert(self, tokens):
        output = []
        operators = Stack()

        for token in tokens:
            if is_number(token):
                output.append(to_number(token))
            elif token == "(":
                operators.push(token)
            elif token == ")":
                while not operators.is_empty() and operators.peek() != "(":
                    output.append(operators.pop())
                if operators.is_empty():  # this condition for missing '('
                    raise ValueError("Mismatched parentheses: missing '('")
                operators.pop() # pop '('
                if not operators.is_empty() and operators.peek() in FUNCTIONS:
                    output.append(operators.pop())   
            elif token == "!":
                output.append(token)
            elif token in ("neg", "√"):
                operators.push(token)
            elif token in FUNCTIONS:
                operators.push(token)
            elif token in OPERATORS:
                while not operators.is_empty() and self.should_pop(operators.peek(), token):
                    output.append(operators.pop())
                operators.push(token)
            else:
                raise ValueError(f"Unknown token: '{token}'")

        while not operators.is_empty():
            top = operators.pop()
            if top == "(":
                raise ValueError("Mismatched parentheses: missing ')'")
            output.append(top)

        return output

    def should_pop(self, top, token):
        top_precedence = self.get_precedence(top)
        token_precedence = self.get_precedence(token)
        if token == "^":
            return top_precedence > token_precedence
        return top_precedence >= token_precedence

    @staticmethod
    def get_precedence(op):
        return Converter.PRECEDENCE.get(op, 0)


if __name__ == "__main__":
    conv = Converter()
    print(conv.convert(["neg","(","2","-","3",")"]))
