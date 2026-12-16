# Program to print a Diamond pattern (Pyramid + Inverted Pyramid)
num = int(input("Enter number of rows: "))
# Upper half (pyramid)
for row in range(1, num):
    for space in range(num - row):
        print(" ", end=" ")
    for col in range(2 * row - 1):
        print("*", end=" ")
    print()
# Lower half (inverted pyramid)
for row in range(num, 0, -1):
    for space in range(num - row):
        print(" ", end=" ")
    for col in range(2 * row - 1):
        print("*", end=" ")
    print()
