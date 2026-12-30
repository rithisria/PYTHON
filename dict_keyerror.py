student = {"name": "Reethu", "age": 20}
try:
    print(student["salary"])
except KeyError:
    print("Key not found")
else:
    print("No error occurred")
finally:
    print("Program completed")