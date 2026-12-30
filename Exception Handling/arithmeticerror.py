a = 10
b = 0
try:
    print(a / b)
except ArithmeticError:
    print("An arithmetic error occurred")