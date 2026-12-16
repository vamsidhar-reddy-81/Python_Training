# Program to print an Upper Left (inverted left aligned) triangle of stars
num = int(input("Enter number of rows: "))
for row in range(num, 0, -1):
    for col in range(row):
        print("*", end=" ")
    print()
