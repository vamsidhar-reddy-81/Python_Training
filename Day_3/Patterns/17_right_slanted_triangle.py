# Program to print a Right Slanted (skewed) triangle of stars - spaces and stars both increase (1, 3, 5, ...)
num = int(input("Enter number of rows: "))
for row in range(1, num + 1):
    for space in range(row):
        print(" ", end=" ")
    for col in range(2 * row - 1):
        print("*", end=" ")
    print()
