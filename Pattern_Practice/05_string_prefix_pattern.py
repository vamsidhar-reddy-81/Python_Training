# Print all the prefixes of a string
# Example (abc):
# a
# ab
# abc
st = input()
for i in range(len(st)):
    print(st[:i + 1])
