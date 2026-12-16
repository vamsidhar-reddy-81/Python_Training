# Program to print a left aligned triangle where stars increase by 2 each row (2, 4, 6, ...)
num = int(input("Enter number of rows: "))
for row in range(1, num + 1):
    for col in range(2 * row):
        print("*", end=" ")
    print()
