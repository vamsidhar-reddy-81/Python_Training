# Program to print an Hourglass (Sandclock) pattern (Inverted Pyramid + Pyramid)
num = int(input("Enter number of rows: "))
# Upper half (inverted pyramid)
for row in range(num, 0, -1):
    for space in range(num - row):
        print(" ", end=" ")
    for col in range(2 * row - 1):
        print("*", end=" ")
    print()
# Lower half (pyramid) - starts from 2 so the middle star is not repeated
for row in range(2, num + 1):
    for space in range(num - row):
        print(" ", end=" ")
    for col in range(2 * row - 1):
        print("*", end=" ")
    print()
