# Tuple
'''
b = (10, 20, 30)
b[0] = 100 '''

# Tuple is immutable (not changeable)

number_tuple = (10, 20, 30, 40, 50)

print("Before updating:")
print(number_tuple)

# Try to update index 2
number_tuple[2] = 60

print("After updating:")
print(number_tuple)