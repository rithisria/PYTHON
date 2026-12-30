a = (10, 20, 30)
try:
    print(a[5])
except IndexError:
    print("IndexError: Tuple index is out of range")
else:
    print("No error occurred")
finally:
    print("Program completed")