# Inverted triangle of alphabets
# Example (num = 5):
# A B C D E
# A B C D
# A B C
# A B
# A
num = int(input())
for row in range(num, 0, -1):
    for col in range(1, row + 1):
        print(chr(col + 64), end=" ")
    print()
