'''This is a top-down predictive parser. It uses a parsing table and one lookahead symbol to decide which production to apply.
Aim
To implement an LL(1) parser that checks whether an input string is accepted by a given grammar.
Grammar
We'll use this simple grammar:
S->aA
A->bA|epsilon

It accepts strings such as a, ab, abb, abbb.'''


table = {
    "S": {
        "a": ["a", "A"]
    },
    "A": {
        "b": ["b", "A"],
        "$": ["ε"]
    }
}

stack = ["$", "S"]

input_string = input("Enter string: ") + "$"

i = 0

while stack:
    top = stack.pop()
    current = input_string[i]

    if top == "ε":
        continue

    elif top in ["a", "b", "$"]:
        if top == current:
            i += 1
        else:
            print("String Rejected")
            break

    else:
        if current in table[top]:
            production = table[top][current]

            if production != ["ε"]:
                stack.extend(reversed(production))
        else:
            print("String Rejected")
            break

else:
    print("String Accepted")
