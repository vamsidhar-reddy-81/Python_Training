# Program to print a square of stars where the size is given by the user
num = int(input("Enter number of rows: "))
for row in range(num):
    for col in range(num):
        print("*", end=" ")
    print()
