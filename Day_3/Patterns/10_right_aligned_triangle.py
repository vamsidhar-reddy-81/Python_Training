# Program to print a Right Aligned (Lower Right) triangle of stars
num = int(input("Enter number of rows: "))
for row in range(1, num + 1):
    for space in range(num - row):
        print(" ", end=" ")
    for col in range(row):
        print("*", end=" ")
    print()
