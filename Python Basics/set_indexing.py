'''
b = {10, 20, 30}
b.add(40)
print(b) '''

# Set is mutable
# Set does not support indexing

numbers_list = [1, 1, 2, 2, 1, 1, 1, 2, 3]

# Remove duplicates
number_set = set(numbers_list)

print("After removing duplicates:")
print(number_set)

# Add a new element
number_set.add(4)

print("After adding 4:")
print(number_set)