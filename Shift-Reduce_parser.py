'''Aim
To implement a shift-reduce parser for a simple grammar.
Grammar
E->E+E
E->E*E
E->i

Here, i represents an identifier.

A shift-reduce parser uses two main actions:
- Shift: Move the next input symbol onto the stack.
- Reduce: Replace a matching right-hand side with its left-hand side.'''


# Shift-Reduce Parser

stack = []
input_string = input("Enter expression: ") + "$"

i = 0

while i < len(input_string):
    symbol = input_string[i]

    if symbol == "$":
        break

    # SHIFT
    stack.append(symbol)
    print("Shift:", symbol)

    i += 1

    # REDUCE
    while True:
        if stack[-1] == "i":
            stack.pop()
            stack.append("E")
            print("Reduce: E -> i")

        elif len(stack) >= 3 and stack[-3:] == ["E", "+", "E"]:
            stack.pop()
            stack.pop()
            stack.pop()
            stack.append("E")
            print("Reduce: E -> E+E")

        elif len(stack) >= 3 and stack[-3:] == ["E", "*", "E"]:
            stack.pop()
            stack.pop()
            stack.pop()
            stack.append("E")
            print("Reduce: E -> E*E")

        else:
            break

if stack == ["E"]:
    print("String Accepted")
else:
    print("String Rejected")
