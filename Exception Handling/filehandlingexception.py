try:
    f = open("hello.txt", "r")
    print(f.read())
except FileNotFoundError:
    print("Error: File not found")
else:
    print("File read successfully")
finally:
    print("Program completed")