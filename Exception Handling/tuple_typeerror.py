a = (10, 20, 30)
try:
    a[0] = 100
except TypeError:
    print("TypeError: Tuple does not support item assignment")
else:
    print("No error occurred")
finally:
    print("Program completed")