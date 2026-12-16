# To Find Whether the given Number is Perfect or Deficient or Abundant
num = int(input())
start, sum = 1,0
while start < num:
    if num % start == 0:
        sum += start
    start += 1
print("Perfect" if sum == num else "Abundant" if sum > num else "Deficient")