# Given Integer Number Print the no of Active Bits 
num = int(input())
print(bin(num))
count = 0
while num > 0:
    if num &1:
        count += 1
    num = num >> 1
print(count)
