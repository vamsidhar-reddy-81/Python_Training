# Program to understand break, continue and pass statements using while loops
# Break
# break is used to completely stop the loop

print("Break - Example 1 (1 to 5)")
num = 1
while num < 10:
    print(num)
    if num == 5:
        break
    num += 1

print("Break - Example 2 (10 to 5)")
num = 10
while num > 0:
    print(num)
    if num == 5:
        break
    num -= 1

# Continue
# continue skips the current iteration and goes to the next one
# Increment/decrement BEFORE continue, otherwise the loop becomes infinite

print("Continue - Example 1 (1 to 10, skip 5)")
num = 0
while num < 10:
    num += 1
    if num == 5:
        continue
    print(num)

print("Continue - Example 2 (10 to 1, skip 5)")
num = 11
while num > 1:
    num -= 1
    if num == 5:
        continue
    print(num)


# pass does nothing, it is just a placeholder where a statement is required
# The loop continues normally, so 5 is also printed

print("Pass - Example 1 (5 is NOT skipped)")
num = 1
while num < 10:
    if num == 5:
        pass
    print(num)
    num += 1
