# Python Slicing

numbers = [10, 20, 30, 40, 50, 60]

# 1. Basic Slicing
print("Basic Slicing:", numbers[1:4])

# 2. Slicing without Start
print("Without Start:", numbers[:3])

# 3. Slicing without Stop
print("Without Stop:", numbers[2:])

# 4. Full Slicing
print("Full Slicing:", numbers[:])

# 5. Slicing with Step
print("Step Slicing:", numbers[::2])

# 6. Negative Slicing
print("Negative Slicing:", numbers[-3:])

# 7. Reverse Slicing
print("Reverse Slicing:", numbers[::-1])

# 8. Slicing with Negative Step
print("Negative Step:", numbers[4:1:-1])