# String Slicing

name = input("Enter your name: ")

# 1. Basic Slicing
print("Basic Slicing:", name[1:4])

# 2. Without Start
print("Without Start:", name[:3])

# 3. Without Stop
print("Without Stop:", name[2:])

# 4. Full Slicing
print("Full Slicing:", name[:])

# 5. Step Slicing
print("Step Slicing:", name[::2])

# 6. Negative Slicing
print("Negative Slicing:", name[-3:])

# 7. Reverse Slicing
print("Reverse Slicing:", name[::-1])

# 8. Negative Step
print("Negative Step:", name[4:1:-1])