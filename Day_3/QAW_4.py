# Given Integer Number Print the no of Inctive Bits 
# Method 1 using not operator
num = int(input())
print(bin(num))
count = 0
while num > 0:
    if not num &1:
        count += 1
    num = num >> 1
print(count)

# Method 2 Using logs
from math import log2
num = int(input())
no_of_bits = int(log2(num)) + 1
print(no_of_bits)
count = 0
while num > 0:
    if num &1:
        count += 1
    num = num >> 1
#print(count , end = " ")
print(no_of_bits - count)