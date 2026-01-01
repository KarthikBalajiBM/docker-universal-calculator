import math

def calculate(op, value):
    value = float(value)

    ops = {
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "log": math.log10,
        "ln": math.log,
        "sqrt": math.sqrt,
        "fact": math.factorial
    }

    if op not in ops:
        return "Invalid operation"

    if op == "fact":
        if not value.is_integer() or value < 0:
            return "Factorial requires non-negative integer"
        return math.factorial(int(value))

    return ops[op](value)
