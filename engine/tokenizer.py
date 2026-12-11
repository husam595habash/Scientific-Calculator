from engine import constants
from .enums import Operator, Unary, Function, find
from .constants import CONSTANTS


class Tokenizer:

    def tokenize(self, expression):
        tokens = []
        number = ""
        word = ""

        for ch in expression:
            if ch.isdigit():
                number += ch
                self.add_word(word, tokens)
                word = ""
            elif ch == ".":
                self.add_word(word, tokens)
                word = ""
                if "." in number:
                    raise ValueError(f"Invalid number '{number}.'")
                number += ch
            elif ch.isalpha():
                if number:
                    tokens.append(number)
                    number = ""
                word += ch
            else:
                if number:
                    tokens.append(number)
                    number = ""
                self.add_word(word, tokens)
                word = ""
                self.add_symbol(ch, tokens)
        if number:
            tokens.append(number)
        self.add_word(word, tokens)

        return tokens

    @staticmethod
    def add_word(word, tokens):
        if word == "":
            return
        if word == constants.VARIABLE:
            tokens.append(word)
        elif word in CONSTANTS:
            tokens.append(str(CONSTANTS[word]))
        elif find(Function, word):
            tokens.append(find(Function, word))
        else:
            raise ValueError(f"Invalid word '{word}'")

    @staticmethod
    def add_symbol(ch, tokens):
        after_operator = tokens and (isinstance(tokens[-1], Operator) or tokens[-1] in ("(", Unary.NEG, Unary.SQRT))
        if ch == "-" and (not tokens or after_operator):
            tokens.append(Unary.NEG)  # -3, 2*-3, (-3), --3
        elif find(Operator, ch):
            tokens.append(find(Operator, ch))
        elif ch in ("(", ")"):
            tokens.append(ch)
        elif find(Unary, ch):
            tokens.append(find(Unary, ch))
        elif ch != " ":
            raise ValueError(f"Unexpected character '{ch}'")


if __name__ == "__main__":
    expression = input("Expression: ")
    print(Tokenizer().tokenize(expression))
