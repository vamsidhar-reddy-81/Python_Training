# Inverted triangle where every row prints its own row number
# Example (num = 4):
# 1 1 1 1
# 2 2 2
# 3 3
# 4
num = int(input())
start = 1
for row in range(num, 0, -1):
    for col in range(row):
        print(start, end=" ")
    start = start + 1
    print()
