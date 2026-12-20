# find(value, start, end) -> index of the first occurrence, -1 if not found
st = 'this is test string'
print(st.find("i"))          # 2
print(st.find("i", 5))       # 5
print(st.find("i", 5, 10))   # 5
print(st.find("z"))          # -1
