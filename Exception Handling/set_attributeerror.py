a = {10, 20, 30}
try:
    a.append(40)
except AttributeError:
    print("AttributeError: Set has no append method")
else:
    print("No error occurred")
finally:
    print("Program completed")