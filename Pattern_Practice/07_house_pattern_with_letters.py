# Program to print a House pattern using the letter A
#   roof  -> pyramid of A
#   walls -> two vertical lines of A
#   floor -> a full line of A at the bottom
num = int(input("Enter number of rows: "))
for row in range(1, num + 1):
    for space in range(num - row):
        print(" ", end=" ")
    for col in range(2 * row - 1):
        print("A", end=" ")
    print()
for i in range(num - 1):
    for j in range(num * 2 - 1):
        if j == 2 or j == num * 2 - 4 or i == num - 2:
            print("A", end=" ")
        else:
            print(" ", end=" ")
    print()
