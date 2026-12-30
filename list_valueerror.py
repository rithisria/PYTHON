a = [10, 20, 30]
try:
    print(a.index(50))
except ValueError:
    print("Requested value is not present")
else:
    print("Value found successfully")
finally:
    print("Program completed")