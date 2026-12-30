student = {
    "name": "Reethu",
    "age": 20
}
try:
    student.append("CSE")
except AttributeError:
    print("AttributeError: Dictionary has no append method")
else:
    print("No error occurred")
finally:
    print("Program completed")