# Nested Dictionary

students = {
    "student1": {
        "name": "Rithi",
        "gender": "Female",
        "city": "Chennai"
    },
    "student2": {
        "name": "Nandhitha",
        "gender": "Female",
        "city": "Bangalore"
    }
}

# Accessing Values
print("Student 1:", students["student1"]["name"])
print("Student 2:", students["student2"]["name"])

# Accessing Nandhitha's Details
print(students["student2"])

# Updating City
students["student2"]["city"] = "Chennai"

# Adding Age
students["student2"]["age"] = 20

print("Updated Details:", students["student2"])