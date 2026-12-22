# Pattern printing - all patterns in one file
# Every pattern is commented out, remove the # symbols of one pattern at a time to run it
# (the last pattern, Horizontal Zig-Zag, is active)


# Write a Program to print Single star in the Console
# print("*")


# Write a Program to print 10 star in the Console in the Same Line
# for i in range (1,11):
#     print("*", end = " ")
# print()


# Basic Square
# Write a Program to print 10 lines in the Console each line containing 10 stars
# for i in range (1,11):
#     for j in range (1,11):
#         print("*", end = " ")
#     print()


# User input no of Patterns
# num = int(input())
# for i in range (0,num):
#     for j in range (0,num):
#         print("*", end = " ")
#     print()


# Down Left Triangle
# num = int(input())
# for row in range (1,num+1):
#     for column in range (0,row):
#         print("*", end = " ")
#     print()


# Border Square
# num = int(input())
# for row in range (0,num+1):
#     for column in range (0,num+1):
#         if row == 0 or row == num or column == 0 or column == num :
#             print("*", end = " ")
#         else:
#             print(" ", end = " ")
#     print()


# Hollow Lower Left Triangle
# num = int(input())
# for row in range(0,num):
#     for column in range(0,num):
#         if  column  == 0 or column == row or row == num-1:
#             print("*", end = " ")
#         else:
#             print(" ",end = " ")
#     print()


# Square with left Upper Triangle Spaces
# num = int(input())
# for i in range (0,num):
#     for spaces in range(num-i):
#         print(" " , end = " ")
#     for j in range (0,num):
#         print("*", end = " ")
#     print()


# Square with left Lower Triangle Spaces
# num = int(input())
# for i in range (0,num):
#     for spaces in range(i):
#         print(" " , end = " ")
#     for j in range (0,num):
#         print("*", end = " ")
#     print()


# Right Bottom Triangle
# num = int(input())
# for i in range (1,num+1):
#     for spaces in range(num-i):
#         print(" " , end = " ")
#     for j in range(1,i+1):
#         print("*" , end=" ")
#     print()


# Hollow Lower Right Triangle
# num = int(input())
# for row in range(0,num):
#     for column in range(0,num):
#         if  row  == num-1 or column == row or column == num-1:
#             print("*", end = " ")
#         else:
#             print(" ",end = " ")
#     print()


# Hollow Upper Right Triangle
# num = int(input())
# for row in range(0,num):
#     for column in range(0,num):
#         if  row  == 0 or row == column or column == num-1:
#             print("*", end = " ")
#         else:
#             print(" ",end = " ")
#     print()


# Left Upper Triangle
# num = int(input())
# for row in range(num,0,-1):
#     for col in range(1,row+1):
#         print("*",end=" ")
#     print()


# Upper Left Hollow Triangle
# num = int(input())
# for row in range(num,0,-1):
#     for col in range(1,row+1):
#         if  col == 1 or col == row or row == num:
#             print("*", end = " ")
#         else:
#             print(" ",end = " ")
#     print()


# Left Bottom Triangle with the increment of 2 stars starting with 2 , 4 , 6 , ...etc
# num = int(input())
# for row in range(1,num+1):
#     for col in range (1,2 * row + 1):
#         print("*" , end = " ")
#     print()


# Left Bottom Triangle with the increment of 2 stars starting with 1 , 3 , 5 , ...etc
# num = int(input())
# for row in range(1,num+1):
#     for col in range (1,2 * row):
#         print("*" , end = " ")
#     print()


# Right Slanted Triangle
# num = int(input())
# for row in range(1,num+1):
#     for spaces in range(row):
#         print(" " , end = " ")
#     for col in range (1,2 * row):
#         print("*" , end = " ")
#     print()


# Christmas Tree Pattern
# num = int(input())
# for row in range(1,num+1):
#     for spaces in range(num-row):
#         print(" " , end = " ")
#     for col in range (1,2 * row):
#         print("*" , end = " ")
#     print()


# Reverse Christmas Tree
# num = int(input())
# for row in range(num,0,-1):
#     for spaces in range(num-row):
#         print(" " , end = " ")
#     for col in range (1,2 * row):
#         print("*" , end = " ")
#     print()


# Merging of Christmas Tree and Reverse Christmas Tree (Diamond)
# num = int(input())
# for row in range(1,num):
#     for spaces in range(num-row):
#         print(" " , end = " ")
#     for col in range (1,2 * row):
#         print("*" , end = " ")
#     print()
# for row in range(num,0,-1):
#     for spaces in range(num-row):
#         print(" " , end = " ")
#     for col in range (1,2 * row):
#         print("*" , end = " ")
#     print()


# Sandclock
# Merging of Reverse Christmas Tree and Christmas Tree
# num = int(input())
# for row in range(num,0,-1):
#     for spaces in range(num-row):
#         print(" " , end = " ")
#     for col in range (1,2 * row):
#         print("*" , end = " ")
#     print()
# for row in range(1,num):
#     for spaces in range(num-row):
#         print(" " , end = " ")
#     for col in range (1,2 * row):
#         print("*" , end = " ")
#     print()


# Number Patterns
# Row Numbers are same as row number (square)
# num = int(input())
# for row in range(1,num+1):
#     for col in range(1,num+1):
#         print(row,end=" ")
#     print()


# Column Numbers are same as Column number
# num = int(input())
# for row in range(1,num+1):
#     for col in range(1,num+1):
#         print(col,end=" ")
#     print()


# Row Numbers are same as row number (triangle)
# num = int(input())
# for row in range(1,num+1):
#     for col in range(0,row):
#         print(row,end=" ")
#     print()


# Numbers from 0 to num in every row
# num = int(input())
# for row in range(1,num+1):
#     for col in range(0,num+1):
#         print(col,end=" ")
#     print()


# Character Pattern
# num = int(input())
# for row in range(1,num+1):
#     for col in range(1,num+1):
#         print(chr(row+64),end=" ")
#     print()


# Horizontal Zig-Zag
num = int(input())
val = 1
for row in range(1,num+1):
    if row & 1:
        for col in range(1,num+1):
            print(val,end = " ")
            val = val + 1
        val = val + 4
    else:
        for col in range(num+1,1,-1):
            print(val,end = " ")
            val = val - 1
        val = val + 6
    print()
