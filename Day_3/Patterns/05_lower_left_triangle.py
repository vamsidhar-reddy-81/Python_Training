# Program to print a Lower Left (left aligned) triangle of stars
num = int(input("Enter number of rows: "))
for row in range(1, num + 1):
    for col in range(row):
        print("*", end=" ")
    print()
