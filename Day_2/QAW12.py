#Given a +ve Number reverse that number
num = int(input())
num_2 = 0
flag = False
if num<0:
    flag = True
    num = num * -1
while num > 0:
    rem = num%10
    num_2 = num_2 * 10 + rem
    num =  num//10
print(-num_2 if (flag) else num_2)