# Program to print a Parallelogram (square slanting to the left) - spaces form a lower left triangle
num = int(input("Enter number of rows: "))
for row in range(num):
    for space in range(row):
        print(" ", end=" ")
    for col in range(num):
        print("*", end=" ")
    print()
