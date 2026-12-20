# isdecimal() / isdigit() / isnumeric() on different kinds of characters
#   isdecimal -> only decimal digits (0-9)
#   isdigit   -> decimal digits + superscript digits
#   isnumeric -> digits + superscripts + fractions and other numeric characters

value = "10"
print(value.isdecimal())   # True
print(value.isdigit())     # True
print(value.isnumeric())   # True

value = "²"                # superscript two
print(value.isdecimal())   # False
print(value.isdigit())     # True
print(value.isnumeric())   # True

value = "½"                # fraction
print(value.isdecimal())   # False
print(value.isdigit())     # False
print(value.isnumeric())   # True
