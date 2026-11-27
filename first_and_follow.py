'''Aim
To calculate the FIRST and FOLLOW sets of a given grammar.
Basic concept
- FIRST(X): The set of terminals that can appear at the beginning of strings derived from X.
- FOLLOW(X): The set of terminals that can appear immediately after non-terminal X.
Remember:
- FIRST tells us what can come first.
- FOLLOW tells us what can come after.'''


grammar = {
    "S": [["A", "B"]],
    "A": [["a"], ["ε"]],
    "B": [["b"]]
}

non_terminals = list(grammar.keys())
first = {nt: set() for nt in non_terminals}
follow = {nt: set() for nt in non_terminals}

# Calculate FIRST
changed = True
while changed:
    changed = False

    for nt in grammar:
        for production in grammar[nt]:
            for symbol in production:

                if symbol not in grammar:
                    if symbol != "ε":
                        first[nt].add(symbol)
                    else:
                        first[nt].add("ε")
                    break

                before = len(first[nt])
                first[nt].update(first[symbol] - {"ε"})

                if "ε" not in first[symbol]:
                    break

                if before != len(first[nt]):
                    changed = True

            else:
                first[nt].add("ε")

# Calculate FOLLOW
follow["S"].add("$")

changed = True
while changed:
    changed = False

    for nt in grammar:
        for production in grammar[nt]:
            for i, symbol in enumerate(production):

                if symbol in grammar:
                    before = len(follow[symbol])

                    if i + 1 < len(production):
                        next_symbol = production[i + 1]

                        if next_symbol not in grammar:
                            follow[symbol].add(next_symbol)
                        else:
                            follow[symbol].update(
                                first[next_symbol] - {"ε"}
                            )

                            if "ε" in first[next_symbol]:
                                follow[symbol].update(follow[nt])
                    else:
                        follow[symbol].update(follow[nt])

                    if before != len(follow[symbol]):
                        changed = True

# Display results
for nt in grammar:
    print("FIRST(", nt, ") =", first[nt])
    print("FOLLOW(", nt, ") =", follow[nt])
