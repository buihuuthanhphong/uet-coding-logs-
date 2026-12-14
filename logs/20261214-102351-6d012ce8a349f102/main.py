a =input().split()
b = {}
for c,d in a:
  c, d = a.split(":")
  if c in b:
    b[c] = b[c] + d
  else:
    b[c] = [d]


print(b)
