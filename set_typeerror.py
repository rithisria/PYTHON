a = {10, 20, 30}
try:
    a.add([40, 50])
except TypeError:
    print("TypeError: List cannot be added to set")
else:
    print("Element added successfully")
finally:
    print("Program completed")