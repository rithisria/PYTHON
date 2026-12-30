try:
  a=int(input("Enter a number:"))
  b=int(input("Enter another number:"))
  c=a/b
  print(f"The result is {c}")
except ZeroDivisionError:
  print("Cannot divide by zero")
except ValueError:
  print("Invalid input")
else:
  print("Division successful")
finally:
  print("Execution completed")

