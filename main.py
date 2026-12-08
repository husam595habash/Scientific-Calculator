from evaluator import Evaluator
from tokenizer import Tokenizer
from expression_converter import Converter
from utils import format_result

if __name__ == "__main__":
    expression = input("expression: ")
    tokenizer = Tokenizer()
    tokens = tokenizer.tokenize(expression)
    print("tokens = ", tokens)

    converter = Converter()
    converted = converter.convert(tokens)

    print("converted = ", converted)

    evaluator = Evaluator()
    result = evaluator.evaluate(converted)

    print("result = ", format_result(result))
