
from constants import OPERATORS, FUNCTIONS, CONSTANTS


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
        if word in CONSTANTS:
            tokens.append(str(CONSTANTS[word]))
        elif word in FUNCTIONS:
            tokens.append(word)
        else:
            raise ValueError(f"Invalid word '{word}'")


    @staticmethod
    def add_symbol(ch, tokens):
        if ch == "-" and (not tokens or tokens[-1] in OPERATORS + ("(", "neg", "√")):
            tokens.append("neg")  # unary minus: -3, 2*-3, (-3), --3
        elif ch in OPERATORS + ("(", ")", "√", "!"):
            tokens.append(ch)
        elif ch != " ":
            raise ValueError(f"Unexpected character '{ch}'")

if __name__ == "__main__":
    expression = input("Expression: ")
    tokenizer = Tokenizer()
    tokens = tokenizer.tokenize(expression)
    print(tokens)

