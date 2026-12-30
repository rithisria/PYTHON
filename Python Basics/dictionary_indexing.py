'''
c = {"name": "Reethu", "age": 20}
c["age"] = 21
print(c)'''


# Dictionary Mutability

profile_info = {
    "name": "Rithi",
    "gender": "Female",
    "city": "Chennai"
}

print("=" * 50)
print("Before updating:")
print(profile_info)

# Get the city
print("City:", profile_info["city"])

# Update the city
profile_info["city"] = "Bangalore"

print("=" * 50)
print("After updating:")
print(profile_info)

# Add a new key
profile_info["age"] = 20

print("=" * 50)
print("After adding age:")
print(profile_info)