# Program to print a triangle where each row repeats its row number
num = int(input("Enter number of rows: "))
for row in range(1, num + 1):
    for col in range(row):
        print(row, end=" ")
    print()
