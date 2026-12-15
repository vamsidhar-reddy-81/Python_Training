#Given a Positive  Number Print the factors of the Number
num = int(input())
fact = 1
count = 0
while fact < num:
    if num%fact == 0:
        print(fact,end = " ")
    fact = fact + 1
    count += 1
print("\n%d"%count)

#Another Method
#Given a Positive  Number Print the factors of the Number
num = int(input())
fact = 1
count = 0
while fact <= num/2:
    if num%fact == 0:
        print(fact,end = " ")
    fact = fact + 1
    count += 1
print("\n%d"%count)
