try:
    f = open("Documents", "r")
    print(f.read())
except FileNotFoundError:
    print("Error: File not found")
except IsADirectoryError:
    print("Error: This is a directory, not a file")
else:
    print("File read successfully")
finally:
    print("Program completed")