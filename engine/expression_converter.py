from engine import constants
from .Stack import Stack
from .utils import is_number, to_number

from .enums import Operator, Unary, Function


class Converter:

    def convert(self, tokens):
        output = []
        operators = Stack()

        for token in tokens:
            if isinstance(token, Operator):
                while not operators.is_empty() and self.should_pop(operators.peek(), token):
                    output.append(operators.pop())
                operators.push(token)
            elif token is Unary.FACTORIAL:
                output.append(token)
            elif isinstance(token, (Unary, Function)):
                operators.push(token)
            elif token == "(":
                operators.push(token)
            elif token == ")":
                while not operators.is_empty() and operators.peek() != "(":
                    output.append(operators.pop())
                if operators.is_empty():  # this condition for missing '('
                    raise ValueError("Mismatched parentheses: missing '('")
                operators.pop()  # pop '('
                if not operators.is_empty() and isinstance(operators.peek(), Function):
                    output.append(operators.pop())
            elif token == constants.VARIABLE:
                output.append(token)
            elif is_number(token):
                output.append(to_number(token))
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
        if token is Operator.POW:
            return top_precedence > token.precedence
        return top_precedence >= token.precedence

    @staticmethod
    def get_precedence(op):
        return getattr(op, "precedence", 0)   # "(" and functions have none


if __name__ == "__main__":
    from tokenizer import Tokenizer
    print(Converter().convert(Tokenizer().tokenize("-(2-3)")))
