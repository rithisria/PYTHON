# List
'''
a = [10, 20, 30]
a[0] = 100
print(a)'''

# List Mutability

number_list = [100, 200, 300, 400, 500]

print("=" * 50)
print("Before updating:")
print(number_list)

# Update index 2 (300) to 600
number_list[2] = 600

print("=" * 50)
print("After updating index 2:")
print(number_list)