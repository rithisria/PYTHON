a = "hello"
try:
    print(int(a))
except ValueError:
    print("Invalid value for integer conversion")
else:
    print("Conversion successful")
finally:
    print("Program completed")