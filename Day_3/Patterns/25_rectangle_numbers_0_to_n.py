# Program to print numbers 0 to n in every row (n rows)
num = int(input("Enter number of rows: "))
for row in range(1, num + 1):
    for col in range(0, num + 1):
        print(col, end=" ")
    print()
