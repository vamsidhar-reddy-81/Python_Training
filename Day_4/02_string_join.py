# join() -> joins the elements of a collection into a single string
st = ['i', 'am', 'in', 'tec']
print("->".join(st))        # i->am->in->tec
print("".join(st))          # iamintec

# join() works only with strings, so a list of integers raises TypeError
st = [5, 3, 2]
try:
    print("".join(st))
except TypeError as e:
    print("Error:", e)

# Fix: convert every element to a string first
print("".join(map(str, st)))   # 532
