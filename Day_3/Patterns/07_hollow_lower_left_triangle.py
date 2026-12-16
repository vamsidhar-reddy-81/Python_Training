# Program to print a Hollow Lower Left triangle of stars
num = int(input("Enter number of rows: "))
for row in range(num):
    for col in range(num):
        if col == 0 or col == row or row == num - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
