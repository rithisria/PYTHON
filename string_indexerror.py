a = "Python"
try:
    print(a[10])
except IndexError:
    print("String index out of range")
else:
    print("No error occurred")
finally:
    print("Program completed")