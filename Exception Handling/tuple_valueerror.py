a = (10, 20, 30)
try:
    print(a.index(50))
except ValueError:
    print("ValueError: Element not found in tuple")
else:
    print("Element found successfully")
finally:
    print("Program completed")