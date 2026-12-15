num = int(input())
fact = 1
count = 0
num_2 = 0
while fact < num:
    if num%fact == 0:
        num_2 = num_2 + fact
    fact = fact + 1
#print(num_2)
if num >= num_2:
    print("Deficient Number")
else:
    print("Not a Deficient Number")