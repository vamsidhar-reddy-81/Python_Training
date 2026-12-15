#WRITE A PROGRAM FOR PRINTING N NATURAL NUMBERS WHERE N IS INPUT

#Using While Loop
end = int(input())
st = 1
while st<=end:
    print(st , end = " ")
    st = st + 1
print()
#Usimg for Loop
for i in range(1,end+1):
    print(i , end = " ")
