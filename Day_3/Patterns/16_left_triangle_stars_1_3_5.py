# Program to print a left aligned triangle where stars increase by 2 each row (1, 3, 5, ...)
num = int(input("Enter number of rows: "))
for row in range(1, num + 1):
    for col in range(2 * row - 1):
        print("*", end=" ")
    print()
