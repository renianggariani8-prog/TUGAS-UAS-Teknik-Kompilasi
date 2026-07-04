import re

source_code = """
if (x > 5) {
    y = 1;
}
else {
    y = 0;
}
"""

print("===== SOURCE CODE =====")
print(source_code)

def lexical_analysis():

    token_pattern = r'if|else|[A-Za-z_]\w*|\d+|>=|<=|==|!=|>|<|=|\(|\)|\{|\}|;'

    tokens = re.findall(token_pattern, source_code)

    print("\n===== ANALISIS LEKSIKAL =====")

    print(tokens)

    return tokens


def syntax_analysis(tokens):

    ast = {
        "type": "IF",
        "condition": {
            "left": tokens[2],
            "operator": tokens[3],
            "right": tokens[4]
        },
        "if_body": {
            "variable": tokens[7],
            "value": tokens[9]
        },
        "else_body": {
            "variable": tokens[14],
            "value": tokens[16]
        }
    }

    print("\n===== ANALISIS SINTAKSIS (AST) =====")
    print(ast)

    return ast

tokens = lexical_analysis()

ast = syntax_analysis(tokens)

def semantic_analysis(ast):

    variables = ["x", "y"]

    if ast["condition"]["left"] not in variables:
        print("Semantic Error: Variabel belum dideklarasikan.")
        return

    print("\n===== ANALISIS SEMANTIK =====")
    print("Semantic Valid")

    tokens = lexical_analysis()

ast = syntax_analysis(tokens)

semantic_analysis(ast)

def generate_TAC(ast):

    print("\n===== THREE ADDRESS CODE =====")

    condition = ast["condition"]

    print(f"ifFalse {condition['left']} {condition['operator']} {condition['right']} goto L1")

    print(f"{ast['if_body']['variable']} = {ast['if_body']['value']}")

    print("goto L2")

    print("L1:")

    print(f"{ast['else_body']['variable']} = {ast['else_body']['value']}")

    print("L2:")

    tokens = lexical_analysis()

ast = syntax_analysis(tokens)

semantic_analysis(ast)

generate_TAC(ast) 