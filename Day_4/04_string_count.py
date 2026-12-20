# count(value, start, end) -> number of occurrences of a value
st = 'this is test string'
print(st.count("i"))          # 3
print(st.count("i", 5))       # 2  (search from index 5)
print(st.count("i", 5, 10))   # 1  (search between index 5 and 9)
