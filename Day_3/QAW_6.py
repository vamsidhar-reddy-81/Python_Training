# Check the Given Number is Armstrong or not
#  Armstrong Number :- Sum of each digit raised to the power of no 
#                      digits is equal to original number
from math import log10
num = int(input())
nod = int(log10(num)) + 1
safe,sum = num,0
while num :
    val = num % 10
    num //= 10
    sum = sum + (val ** nod)
print("Yes" if sum == safe else "No")