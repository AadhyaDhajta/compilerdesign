'''CLR stands for Canonical LR Parser. It is a powerful bottom-up parser that uses LR(1) items, meaning it considers one lookahead symbol.
Aim
To implement a CLR parser using ACTION and GOTO parsing tables.

We'll use the same simple grammar for a practical demonstration:
S->aA
A->b

Valid input: ab'''


action = {
    0: {"a": "S2"},
    1: {"$": "ACCEPT"},
    2: {"b": "S3"},
    3: {"$": "R2"},
    4: {"$": "R1"}
}

goto = {
    0: {"S": 1},
    2: {"A": 4}
}

# Productions
# R1: S -> aA
# R2: A -> b

productions = {
    1: ("S", 2),
    2: ("A", 1)
}

stack = [0]
input_string = input("Enter string: ") + "$"
i = 0

while True:
    state = stack[-1]
    symbol = input_string[i]

    if symbol not in action.get(state, {}):
        print("String Rejected")
        break

    operation = action[state][symbol]

    if operation == "ACCEPT":
        print("String Accepted")
        break

    elif operation[0] == "S":
        next_state = int(operation[1:])
        stack.append(symbol)
        stack.append(next_state)
        i += 1

    elif operation[0] == "R":
        rule = int(operation[1:])
        lhs, length = productions[rule]

        for _ in range(2 * length):
            stack.pop()

        state = stack[-1]
        stack.append(lhs)
        stack.append(goto[state][lhs])
