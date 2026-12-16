# Program to print a square where every number is the same as its row number
num = int(input("Enter number of rows: "))
for row in range(1, num + 1):
    for col in range(1, num + 1):
        print(row, end=" ")
    print()
