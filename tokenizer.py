
from constants import OPERATORS

class Tokenizer:

    def tokenize(self, expression):
        tokens = []
        number = ""

        for ch in expression:
            if ch.isdigit():
                number += ch
            elif ch == ".":
                if "." in number:
                    raise ValueError(f"Invalid number '{number}.'")
                number += ch
            else:
                if number:
                    tokens.append(number)
                    number = ""
                if ch == "-" and (not tokens or tokens[-1] in OPERATORS + ("(", "neg", "√")):
                    tokens.append("neg")  # unary minus: -3, 2*-3, (-3), --3
                elif ch in ("√", "!"):
                    tokens.append(ch)   # square root: √9, √(4+5)    factorial: 5!, (2+3)!
                elif ch in OPERATORS + ("(", ")"):
                    tokens.append(ch)
                elif ch != " ":
                    raise ValueError(f"Unexpected character '{ch}'")


        if number:
            tokens.append(number)

        return tokens

if __name__ == "__main__":
    expression = input("Expression: ")
    tokenizer = Tokenizer()
    tokens = tokenizer.tokenize(expression)
    print(tokens)

