a = "Python"
try:
    a.append("Java")
except AttributeError:
    print("Method does not exist")
else:
    print("No error occurred")
finally:
    print("Program completed")