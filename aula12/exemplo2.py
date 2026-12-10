python = {"Ana", "Bruno", "Carlos", "Daniel"}
ia = {"Carlos", "Daniel", "Eduardo", "Fernanda"}
web = {"Ana", "Carlos", "Gabriel", "Helena"}

print(python | ia | web)
print(python.union(ia).union(web))

print(python & ia & web)
print(python.intersection(ia).intersection(web))

print(python - ia - web)
print(python.difference(ia).difference(web))

print(len(python | ia | web))
print(len(python.union(ia).union(web)))
