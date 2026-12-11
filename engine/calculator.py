from .tokenizer import Tokenizer
from .expression_converter import Converter
from .evaluator import Evaluator
from .utils import format_result


def calculate(expression, degree=True):
    tokens = Tokenizer().tokenize(expression)
    postfix = Converter().convert(tokens)
    result = Evaluator(degree).evaluate(postfix)
    return format_result(result)
