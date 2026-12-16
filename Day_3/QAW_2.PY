# To Find Factorial of the Given Number
num = int(input())
current = 2
while num > 1:
    while num % current == 0:
        print(current , end = " ")
        num //= current                         #num = num // current
    current += 1                                # current = current + 1