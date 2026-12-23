# Given a line of words, find the product of the digits present in each word
#   words without any digit are ignored
#
# Example input  : abc12 xyz 3d4
# Example output : ip = [[1, 2], [], [3, 4]]
#                  processed = [[1, 2], [3, 4]]
#                  final = [2, 12]

def extract_digits(word):
    ans = []
    for char in word:
        if char.isdecimal():
            ans.append(int(char))
    return ans

has_digits = lambda li: len(li) != 0

def multiplication(li):
    ans = 1
    for ele in li:
        ans = ans * ele
    return ans

ip = list(map(extract_digits, input().split()))
processed = list(filter(has_digits, ip))
final = list(map(multiplication, processed))
print(f'{ip = }\n{processed = }\n{final = }')
