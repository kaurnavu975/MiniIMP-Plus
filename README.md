# MiniIMP+

MiniIMP+ is a small imperative language implemented in Python. It supports natural-number input, variables, arithmetic expressions, print, `if`/`else`, `while`, comparisons (`>`, `<`, `==`, `!=`), and runtime `assert` statements.


## Requirements
- Python 3 (no third-party packages required)

## Run the example programs
From this directory, run:

```bash
python3 runner.py
```

The runner executes the four required example programs and the distinctive assertion example. It also tests a failed assertion, which should stop execution with an error.

## Input and output
The interpreter is called through `execute(program, inputs)` in `main.py`. `inputs` is a Python list of natural-number values supplied to each `input` statement in order. Output is returned as a list of values produced by `print` statements. Inputs must be non-negative integers (booleans are not accepted). Division is integer floor division; division by zero raises an error. Python integers are arbitrary precision, subject to available memory/time.


## Files
- `main.py` — expression evaluation and statement execution
- `parser.py` — tokenizer and parser for MiniIMP+ source code
- `runner.py` — runs the sample programs
- `programs/` — example source files
