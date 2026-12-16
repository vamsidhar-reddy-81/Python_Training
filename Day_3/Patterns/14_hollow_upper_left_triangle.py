# Program to print a Hollow Upper Left triangle of stars
num = int(input("Enter number of rows: "))
for row in range(num):
    for col in range(num):
        if row == 0 or col == 0 or row + col == num - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
