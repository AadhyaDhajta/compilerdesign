'''This is a bottom-up parser that uses precedence relations between operators to decide when to shift and when to reduce.
Aim
To implement an operator precedence parser for arithmetic expressions.
Basic idea
Operator precedence helps determine which operator should be evaluated first.

For example:
- * has higher precedence than +.
- + has lower precedence than *.
- Parentheses have the highest priority.
We'll use a simple expression grammar with identifiers (i), +, and *.'''


# Operator Precedence Parser

precedence = {
    "+": 1,
    "*": 2,
    "i": 3,
    "$": 0
}

stack = ["$"]
input_string = input("Enter expression: ") + "$"

i = 0

while True:
    top = stack[-1]

    # Find topmost terminal
    if top == "E":
        top = stack[-2]

    current = input_string[i]

    if stack == ["$", "E"] and current == "$":
        print("String Accepted")
        break

    # SHIFT
    if precedence[top] <= precedence[current]:
        stack.append(current)
        i += 1
        print("Shift:", current)

    # REDUCE
    else:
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
            print("String Rejected")
            break
