try:
    f = open("secret.txt", "r")
    print(f.read())
except FileNotFoundError:
    print("Error: File not found")
except PermissionError:
    print("Error: Permission denied")
else:
    print("File read successfully")
finally:
    print("Program completed")