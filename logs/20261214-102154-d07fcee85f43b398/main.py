a =input().split()
b = {}
for c,d in a.items():
  if c in b:
    b[c] = b[c] + d
  else:
    b[c] = [d]


print(b)
