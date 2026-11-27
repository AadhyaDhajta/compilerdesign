'''Aim
To implement a recursive descent parser for a simple arithmetic expression using grammar rules.
Grammar
We'll use this grammar:
E->TE'
E'->+TE'|epsilon
T->FT'
T'->*FT'|epsilon
F->(E)|i

Here, i represents an identifier.

This grammar allows expressions such as:
- i+i
- i*i
- i+i*i
- (i+i)*i'''

class Parser:
    def __init__(self, text):
        self.text = text.replace(" ", "")
        self.pos = 0

    def match(self, char):
        if self.pos < len(self.text) and self.text[self.pos] == char:
            self.pos += 1
            return True
        return False

    def E(self):
        self.T()
        self.E1()

    def E1(self):
        if self.match("+"):
            self.T()
            self.E1()

    def T(self):
        self.F()
        self.T1()

    def T1(self):
        if self.match("*"):
            self.F()
            self.T1()

    def F(self):
        if self.match("i"):
            return
        elif self.match("("):
            self.E()
            if not self.match(")"):
                raise Exception("Missing )")
        else:
            raise Exception("Invalid expression")

    def parse(self):
        self.E()
        if self.pos == len(self.text):
            print("String Accepted")
        else:
            print("String Rejected")


text = input("Enter expression: ")

try:
    parser = Parser(text)
    parser.parse()
except:
    print("String Rejected")
