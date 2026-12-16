# Program to print numbers in a Horizontal Zig-Zag (snake) pattern
num = int(input("Enter number of rows: "))
for row in range(1, num + 1):
    start = (row - 1) * num + 1
    numbers = list(range(start, start + num))
    if row % 2 == 0:
        numbers.reverse()
    for n in numbers:
        print(n, end=" ")
    print()
