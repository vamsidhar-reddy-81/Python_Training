# Program to print a square where every letter is the same in a row (A, B, C, ...)
num = int(input("Enter number of rows: "))
for row in range(1, num + 1):
    for col in range(1, num + 1):
        print(chr(row + 64), end=" ")
    print()
