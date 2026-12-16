# Program to print a Parallelogram (square slanting to the right) - spaces form an upper left triangle
num = int(input("Enter number of rows: "))
for row in range(num):
    for space in range(num - row - 1):
        print(" ", end=" ")
    for col in range(num):
        print("*", end=" ")
    print()
