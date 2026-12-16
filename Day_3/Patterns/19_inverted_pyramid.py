# Program to print an Inverted Pyramid (Reverse Christmas Tree) pattern of stars
num = int(input("Enter number of rows: "))
for row in range(num, 0, -1):
    for space in range(num - row):
        print(" ", end=" ")
    for col in range(2 * row - 1):
        print("*", end=" ")
    print()
