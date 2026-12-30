try:
    f = open("hello.txt", "r")
    print(f.read())
except OSError:
    print("Error: File operation failed")
else:
    print("File read successfully")
finally:
    print("Program completed")