# Program to print a Hollow Lower Right triangle of stars
num = int(input("Enter number of rows: "))
for row in range(num):
    for col in range(num):
        if row == num - 1 or col == num - 1 or col == num - 1 - row:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
