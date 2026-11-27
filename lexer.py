'''A lexical analyzer is the first phase of a compiler. It reads source code and converts it into tokens.

Aim
To implement a lexical analyzer that identifies keywords, identifiers, operators, and numbers in a given input statement.'''

import re

keywords = ["int", "float", "if", "else", "while", "return"]

operators = ["+", "-", "*", "/", "=", ">", "<"]

code = input("Enter a statement: ")

tokens = re.findall(r"[a-zA-Z_]\w*|\d+|[+\-*/=<>]", code)

for token in tokens:
    if token in keywords:
        print(token, "-> Keyword")
    elif token.isdigit():
        print(token, "-> Number")
    elif token in operators:
        print(token, "-> Operator")
    else:
        print(token, "-> Identifier")
