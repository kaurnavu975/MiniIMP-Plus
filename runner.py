from main import execute
from parser import parse

def run_file(filename, inputs):
    with open(filename, "r") as file:
        source_code = file.read()

    program = parse(source_code)
    result = execute(program, inputs)

    print(filename, "Output:", result)


# Addition: 4 + 6
run_file("programs/addition.imp", [4, 6])

# Half: floor(9 / 2)
run_file("programs/half.imp", [9])

# Factorial: 5!
run_file("programs/factorial.imp", [5])

# Fibonacci: F7
run_file("programs/fibonacci.imp", [7])