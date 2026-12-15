#Given a Number print the no of digits 
num = int(input())
count = 0
if num<0:
    num = num * -1
while num:
    count = count+1
    num =  num//10
print(count)