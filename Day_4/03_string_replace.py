# replace(old, new, count) -> replaces occurrences of a substring
st = 'this is test string'
print(st.replace('is', 'was'))      # thwas was test string
print(st.replace('is', 'was', 1))   # thwas is test string  (only the first occurrence)
print(st.replace('i', 'was'))       # thwass wass test strwasng
