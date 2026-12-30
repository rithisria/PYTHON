a = "Hello"
b = 10
try:
    print(a + b)
except TypeError:
    print("Cannot add string and integer")
else:
    print("No error occurred")
finally:
    print("Program completed")