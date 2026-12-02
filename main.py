def evaluate(expression, memory):
    """Evaluate an expression using stored variable values."""
    kind = expression[0]

    if kind == "number":
        return expression[1]

    elif kind == "variable":
        name = expression[1]
        if name not in memory:
            raise ValueError("Variable '" + name + "' has not been defined.")
        return memory[name]

    elif kind == "add":
        return evaluate(expression[1], memory) + evaluate(expression[2], memory)

    elif kind == "subtract":
        return evaluate(expression[1], memory) - evaluate(expression[2], memory)

    elif kind == "multiply":
        return evaluate(expression[1], memory) * evaluate(expression[2], memory)

    elif kind == "divide":
        left = evaluate(expression[1], memory)
        right = evaluate(expression[2], memory)

        if right == 0:
            raise ValueError("Cannot divide by zero.")

        return left // right

    elif kind == "greater_than":
        return evaluate(expression[1], memory) > evaluate(expression[2], memory)

    elif kind == "less_than":
        return evaluate(expression[1], memory) < evaluate(expression[2], memory)

    elif kind == "equal":
        return evaluate(expression[1], memory) == evaluate(expression[2], memory)

    elif kind == "not_equal":
        return evaluate(expression[1], memory) != evaluate(expression[2], memory)

    else:
        raise ValueError("Unknown expression: " + str(kind))


def execute(program, inputs):
    """Execute a MiniIMP+ program."""

    memory = {}
    input_position = [0]
    output = []

    def run_block(commands):
        for command in commands:
            kind = command[0]

            # Input
            if kind == "input":
                name = command[1]

                if input_position[0] >= len(inputs):
                    raise ValueError("Not enough input values provided.")

                value = inputs[input_position[0]]

                if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                    raise ValueError("Input must be a natural number.")

                memory[name] = value
                input_position[0] += 1

            # Assignment
            elif kind == "assign":
                name = command[1]
                expression = command[2]
                memory[name] = evaluate(expression, memory)

            # Output
            elif kind == "print":
                expression = command[1]
                output.append(evaluate(expression, memory))

            # If / Else
            elif kind == "if":
                condition = command[1]
                then_block = command[2]
                else_block = command[3]

                if evaluate(condition, memory):
                    run_block(then_block)
                else:
                    run_block(else_block)

            # Assertion (Distinctive feature)
            elif kind == "assert":
                condition = command[1]

                if not evaluate(condition, memory):
                    raise ValueError("Assertion failed: condition is false.")

            # While loop
            elif kind == "while":
                condition = command[1]
                body = command[2]

                while evaluate(condition, memory):
                    run_block(body)

            else:
                raise ValueError("Unknown command: " + str(kind))

    run_block(program)

    return output