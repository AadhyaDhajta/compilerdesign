'''LALR stands for Look-Ahead LR Parser.

It's a bottom-up parser that combines similar LR states to produce a smaller parsing table than a canonical LR(1) parser.
Aim
To implement a simple LALR parser using ACTION and GOTO tables.

For a practical demonstration, we'll use a small grammar:
S->aA
A->b

The valid input is ab.'''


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
