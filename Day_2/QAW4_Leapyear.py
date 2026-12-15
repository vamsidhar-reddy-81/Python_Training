year = int(input())
if (year % 4 == 0 and year %100 != 0) or year % 400 == 0:
    print("Leap")
else:
    print("Not a Leap Year")

#Another Method
year = int(input())
if year % 4 == 0:
    if year%400 == 0:
        if year%100 != 100:
            print("Leap Year")
        else:
            print("Not a Leap Year")
    else:
        print("Leap Year")    
else:
    print("Not a Leap Year")


#Another Method .   This Code is Having Mistakes Rectify while using
year = int(input())
if any([year % 400 == 0] ,all([year % 4 == 0 , year %100 != 0])):
    print("Leap")
else:
    print("Not a Leap Year")