a =input().split()
b = {}
for item in a:
  c, d = a.split(":")
  if c in b:
    b[c] = b[c] + d
  else:
    b[c] = [d]
print(b)
