num1 = int(input())
num2 = int(input())
num3 = int(input())
if num1 > num2:
    if num1 > num3:
        print("Num1 is Largest")
    else:
        print("Num3 is Largest")
else:
    if num2 > num3:
        print("Num2 is Largest")
    else:
        print("Num3 is Largest")


#Another Method
if num1 >= num2 and num1 >= num3:
    print("num1")
elif num2 >= num3:
    print("Num2")
else:
    print("Num3")