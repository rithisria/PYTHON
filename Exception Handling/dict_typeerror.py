student = {"name": "Reethu"}
try:
    student[["age"]] = 20
except TypeError:
    print("Invalid key type")
else:
    print("Value added successfully")
finally:
    print("Program completed")