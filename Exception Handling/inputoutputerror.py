try:
    f = open("hello.txt", "r")
    print(f.read())
except IOError:
    print("Error: Input or output operation failed")
else:
    print("File operation successful")
finally:
    print("Program completed")