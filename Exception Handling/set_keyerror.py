a = {10, 20, 30}
try:
    a.remove(50)
    print(a)
except KeyError:
    print("KeyError: Element not found in set")
else:
    print("Element removed successfully")
finally:
    print("Program completed")