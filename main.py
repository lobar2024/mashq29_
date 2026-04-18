def calc(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b if b != 0 else "Xato"
    else:
        return "Noto‘g‘ri operator"

print(calc(10, 5, "+"))
