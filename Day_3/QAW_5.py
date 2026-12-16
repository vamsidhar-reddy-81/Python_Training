# Check the given number is prime or not
# Method 1
num = int(input())
count = 0
for i in range(1,num+1):
    if num % i == 0:
        count += 1
print("Prime" if count == 2 else "Not a Prime")

# Method 2
num = int(input())
count = 0
for i in range(2,num):
    if num % i == 0:
        count += 1
print("Prime" if count == 0 else "Not a Prime")


# Method 3
num = int(input())
count = 0
num //= 2
for i in range(2,num):
    if num % i == 0:
        count += 1
print("Prime" if count == 0 else "Not a Prime")


# Method 4
num = int(input())
count = 0
for i in range(2,int(num ** 0.5)+1):
    if num % i == 0:
        count += 1
print("Prime" if count == 0 else "Not a Prime")

#Method 5
num = int(input())
for i in range(2,int(num ** 0.5)+1):
    if num % i == 0:
        print("Not a Prime")
        break
else:                                       # for loop break ayithene else block execute avuthundhi
    print("Prime")                  