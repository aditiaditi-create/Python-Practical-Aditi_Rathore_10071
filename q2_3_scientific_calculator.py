# Name: Aditi Rathore
# Roll Number: 10071
# Unit: 2
# Question Number: 2.3 - Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []   # in-memory list of valid calculations


def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b          # may raise ZeroDivisionError
def power(a, b): return math.pow(a, b)   # may raise OverflowError


def sqrt(a):
    if a < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number.")
    return math.sqrt(a)


def log(a): return math.log10(a)     # ValueError for <= 0
def sin(a): return round(math.sin(math.radians(a)), 10)
def cos(a): return round(math.cos(math.radians(a)), 10)
def tan(a): return round(math.tan(math.radians(a)), 10)


BINARY = {"1": ("Add", add, "+"), "2": ("Subtract", sub, "-"),
          "3": ("Multiply", mul, "*"), "4": ("Divide", div, "/"),
          "5": ("Power", power, "^")}
UNARY = {"6": ("Square root", sqrt), "7": ("Log10", log),
         "8": ("Sin (deg)", sin), "9": ("Cos (deg)", cos), "10": ("Tan (deg)", tan)}


def calculate(choice):
    ok = False
    try:
        if choice in BINARY:
            name, func, sym = BINARY[choice]
            a = float(input("First number : "))
            b = float(input("Second number: "))
            result = func(a, b)
            expr = f"{a} {sym} {b}"
        else:
            name, func = UNARY[choice]
            a = float(input("Number: "))
            result = func(a)
            expr = f"{name}({a})"
    except ValueError:
        print("Error: invalid input or math domain error (ValueError).")
    except ZeroDivisionError:
        print("Error: division by zero is not allowed.")
    except OverflowError:
        print("Error: result is too large (OverflowError).")
    except NegativeSqrtError as e:
        print("Error:", e)
    else:
        print(f"Result: {expr} = {result}")
        history.append({"expression": expr, "result": result})
        ok = True
    finally:
        print(f"[Audit] Operation finished. Valid calculations so far: {len(history)}")
    return ok


def main():
    while True:
        print("\n--- Scientific Calculator ---")
        for k, v in BINARY.items():
            print(f"{k}. {v[0]}")
        for k, v in UNARY.items():
            print(f"{k}. {v[0]}")
        print("11. Show history\n0. Exit")
        ch = input("Choice: ").strip()
        if ch == "0":
            break
        elif ch == "11":
            for i, h in enumerate(history, 1):
                print(f"{i}. {h['expression']} = {h['result']}")
            if not history:
                print("No history yet.")
        elif ch in BINARY or ch in UNARY:
            calculate(ch)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
