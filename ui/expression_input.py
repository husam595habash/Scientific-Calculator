import re
from decimal import Decimal, InvalidOperation

from engine.calculator import calculate
from engine import constants

MAX_LENGTH = 30  # longest expression the user can type
SIGN_ALLOW_AFTER = ("", "(", "×", "^", "%", "/")
TYPED_OPERATORS = constants.OPERATORS + ("×",)   # "+", "-", "*", "/", "%", "^", "×"  (the × key types "×", the engine reads "*")
VALUE_ENDINGS = (")", ".", "!") + tuple(constants.CONSTANTS)  # a number, ")" or a constant like "π" cannot be followed by another number or constant



class ExpressionInput:
    def __init__(self, text=""):
        self.text = text                  # the expression, as shown on the display
        self.result = "0"                # the last result
        self.just_calculated = False     # True right after "=" shows a result
        self.degrees = True

    def set_degrees(self, degrees):
        self.degrees = degrees

    def fits(self, *pieces):
        """True if joining these pieces would stay within MAX_LENGTH."""
        return sum(len(piece) for piece in pieces) <= MAX_LENGTH

    def add(self, text):
        if text[0] in TYPED_OPERATORS:     # "x²" adds "^2", so look at the first character only
            self.add_operator(text)
        else:
            self.add_text(text)

    def add_text(self, text):
        start = self.text
        if self.just_calculated:
            result = self.result_as_text()
            if (text[0].isalpha() and text not in constants.CONSTANTS) or text[0] == "√":
                if result is not None:
                    self.text = text + result  # sin( + 5 -> sin(5
                    self.just_calculated = False
                return
            start = "" if text in ("(",) + tuple(constants.CONSTANTS) else (result or "")
        if not self.can_add(start, text):
            return
        self.text = start + text
        self.just_calculated = False

    def add_answer(self):
        answer = self.result_as_text()
        start = "" if self.just_calculated else self.text   # after "=" the answer starts a new expression
        last = start[-1:]
        if answer is None or last.isdigit() or last in VALUE_ENDINGS:
            return
        if not self.fits(start, answer):
            return
        self.text = start + answer
        self.just_calculated = False

    def add_operator(self, text):
        symbol = text[0]
        if self.just_calculated:
            start = self.result_as_text()
            if start is None:
                return   # cannot continue from this result
            self.text = start   # continue from the result: 15 then + gives 15+
            self.just_calculated = False

        last = self.text[-1:]
        negative_ok = symbol == "-" and last in SIGN_ALLOW_AFTER    # -3, (-3, 2^-3
        if not negative_ok:
            while self.text[-1:] in TYPED_OPERATORS: # "+", "-", "*", "/", "%", "^", "*"
                self.text = self.text[:-1]   # 7+ then × replaces + with ×
            if self.text == "" or self.text.endswith("("):
                return   # nothing to operate on yet: ignore the click
        if not self.fits(self.text, text):
            return   # expression is too long: ignore the click
        self.text += text

    def can_add(self, start, text):
        ## True if text can be typed after start (a digit, a dot or a parenthesis)
        last = start[-1:]
        if not self.fits(start, text):
            return False   # expression is too long
        if text == ".":
            number = re.search(r"[0-9.]*$", start).group()   # the number being typed
            return "." not in number and last not in (")",) + tuple(constants.CONSTANTS)   # one dot per number
        if text == "!":
            return last.isdigit() or last in (")", "!")   # factorial comes after a number
        if text == "(" or text[0].isalpha():
            return not (last.isdigit() or last in VALUE_ENDINGS)   # the engine has no 2(3)
        if text == ")":
            return start.count("(") > start.count(")") and (last.isdigit() or last in VALUE_ENDINGS)
        return last not in (")", "!") + tuple(constants.CONSTANTS)   # a digit right after one of these would need an invisible ×

    def result_as_text(self):
        if "E" in self.result or "e" in self.result:
            return None   # exponent form: the engine cannot read it
        if len(self.result) > MAX_LENGTH:
            return None   # too long to continue from
        return self.result

    def backspace(self):
        self.text = self.text[:-1]   # delete the last character
        self.just_calculated = False

    def clear(self):
        self.text = ""
        self.result = "0"
        self.just_calculated = False

    def equals(self):
        expression = self.text
        if expression[-1:] in TYPED_OPERATORS + ("(",):
            return  # reject expressions like 808+ or 10%
        expression += ")" * (expression.count("(") - expression.count(")"))   # "(2+3" is calculated as "(2+3)"

        expression = expression.replace("×", "*")  # engine understands * not ×

        try:
            self.result = calculate(expression, self.degrees)
        except ValueError:
            self.just_calculated = False   # bad expression: show nothing, the user keeps editing
            return
        self.just_calculated = True

    def negate(self):
        negative_number = re.search(r"\(-([0-9.]+)\)$", self.text)
        if negative_number:
            self.text = self.text[:negative_number.start()] + self.text[negative_number.start():].strip("(").strip(")").strip("-") # (-5) -> 5
        else:
            positive_number = re.search(r"[0-9.]+$", self.text)
            if positive_number is None or not self.fits(self.text[:positive_number.start()], "(-", positive_number.group(), ")"):
                return
            self.text = self.text[:positive_number.start()] + "(-" + positive_number.group() + ")"  # 5 -> (-5)
        self.just_calculated = False


    def percent(self):
        matched = re.search(r"[0-9.]+$", self.text)
        if matched is None:
            return

        try:
            value = Decimal(matched.group()) / 100
        except InvalidOperation:
            return

        new_text = self.text[:matched.start()] + format(value.normalize(), "f")
        if not self.fits(new_text):
            return
        self.text = new_text
        self.just_calculated = False

    def one_over(self):
        last_number = re.search(r"[0-9.]+$", self.text)
        if last_number is None or not self.fits(self.text[:last_number.start()], "(1/", last_number.group(), ")"):
            return
        self.text = self.text[:last_number.start()] + "(1/" + last_number.group() + ")"  # 4 -> (1/4)
        self.just_calculated = False



