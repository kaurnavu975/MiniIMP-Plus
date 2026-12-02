from main import execute
import re


def tokenize(source):
    pattern = r"""
        \d+
        |[A-Za-z_][A-Za-z0-9_]*
        |:=|==|!=
        |[+\-*/<>]
        |[();]
    """

    return re.findall(pattern, source, re.VERBOSE)


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current(self):
        if self.position < len(self.tokens):
            return self.tokens[self.position]
        return None

    def consume(self, expected=None):
        token = self.current()

        if token is None:
            raise ValueError("Unexpected end of program.")

        if expected is not None and token != expected:
            raise ValueError("Expected " + expected + ", got " + token)

        self.position += 1
        return token

    def parse_program(self):
        commands = []

        while self.current() is not None:
            commands.append(self.parse_statement())

        return commands

    def parse_statement(self):
        token = self.current()

        # Input
        if token == "input":
            self.consume("input")
            name = self.consume()
            self.consume(";")
            return ("input", name)

        # Print
        elif token == "print":
            self.consume("print")
            expression = self.parse_expression()
            self.consume(";")
            return ("print", expression)

        # If / Else
        elif token == "if":
            self.consume("if")
            condition = self.parse_condition()
            self.consume("then")

            then_block = self.parse_block(("else", "end"))

            if self.current() == "else":
                self.consume("else")
                else_block = self.parse_block(("end",))
            else:
                else_block = []

            self.consume("end")

            return ("if", condition, then_block, else_block)

        # Assert - distinctive MiniIMP+ feature
        elif token == "assert":
            self.consume("assert")
            condition = self.parse_condition()
            self.consume(";")

            return ("assert", condition)

        # While
        elif token == "while":
            self.consume("while")
            condition = self.parse_condition()
            self.consume("do")

            body = self.parse_block(("end",))
            self.consume("end")

            return ("while", condition, body)

        # Assignment
        else:
            name = self.consume()
            self.consume(":=")
            expression = self.parse_expression()
            self.consume(";")

            return ("assign", name, expression)

    def parse_block(self, stop_tokens):
        commands = []

        while self.current() is not None and self.current() not in stop_tokens:
            commands.append(self.parse_statement())

        return commands

    # Conditions
    def parse_condition(self):
        left = self.parse_expression()
        operator = self.consume()
        right = self.parse_expression()

        if operator == ">":
            return ("greater_than", left, right)

        elif operator == "<":
            return ("less_than", left, right)

        elif operator == "==":
            return ("equal", left, right)

        elif operator == "!=":
            return ("not_equal", left, right)

        else:
            raise ValueError("Unknown comparison operator: " + operator)

    # Addition and subtraction
    def parse_expression(self):
        left = self.parse_term()

        while self.current() in ("+", "-"):
            operator = self.consume()
            right = self.parse_term()

            if operator == "+":
                left = ("add", left, right)
            else:
                left = ("subtract", left, right)

        return left

    # Multiplication and division
    def parse_term(self):
        left = self.parse_factor()

        while self.current() in ("*", "/"):
            operator = self.consume()
            right = self.parse_factor()

            if operator == "*":
                left = ("multiply", left, right)
            else:
                left = ("divide", left, right)

        return left

    # Numbers, variables and parentheses
    def parse_factor(self):
        token = self.current()

        if token is None:
            raise ValueError("Unexpected end of expression.")

        if token.isdigit():
            self.consume()
            return ("number", int(token))

        elif token == "(":
            self.consume("(")
            expression = self.parse_expression()
            self.consume(")")
            return expression

        else:
            name = self.consume()
            return ("variable", name)


def parse(source):
    tokens = tokenize(source)
    parser = Parser(tokens)

    return parser.parse_program()


# Tests
if __name__ == "__main__":

    # IF / ELSE test
    source = """
    input n;
    if n > 5 then
        print 100;
    else
        print 0;
    end
    """

    program = parse(source)
    result = execute(program, [7])
    print("IF/ELSE output:", result)

    # WHILE test
    source = """
    x := 3;
    while x > 0 do
        print x;
        x := x - 1;
    end
    """

    program = parse(source)
    result = execute(program, [])
    print("WHILE output:", result)

    # ASSERT test - condition true
    source = """
    input n;
    assert n > 0;
    result := n * 2;
    print result;
    """

    program = parse(source)
    result = execute(program, [5])
    print("ASSERT valid output:", result)

    # ASSERT test - condition false
    source = """
    input n;
    assert n > 0;
    print n;
    """

    program = parse(source)

    try:
        result = execute(program, [0])
        print("ASSERT invalid output:", result)
    except ValueError as error:
        print("ASSERT invalid correctly stopped:", error)