#GIVEN A NUMBER PRINT THE DIGITS OF THE NUMBERIN THE REVERSE ORDER
num = int(input())
while num > 0:
    rem = num%10
    print(rem, end = "")
    num =  num//10


# Modified
num = int(input())
while num > 0:
    print(num%10, end = "")
    num =  num//10
