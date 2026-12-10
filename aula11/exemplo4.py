a = {1, 2, 3, 4, 5, 6}
b = {4, 5, 6, 7, 8, 9}

print(a | b)
print(a.union(b))

print(a - b)
print(a.difference(b))

print(a & b)
print(a.intersection(b))

print(a ^ b)
print(a.symmetric_difference(b))

print(a <= b)
print(a.issubset(b))