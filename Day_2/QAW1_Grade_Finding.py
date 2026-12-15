#print the Grade Achieved by a Student on Following Data
#92-100 - O
#82-91 - S
#72 - 81 - A
#below 72 - Fail

marks = int(input())
if 92 < marks > 100:
    print("O") 
elif 82 < marks > 92:
    print("S") 
elif 72 < marks > 82:
    print("A") 
else:
    print("Fail")