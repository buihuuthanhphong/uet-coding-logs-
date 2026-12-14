a = eval(input())
b = eval(input())
for c,d in a.items():
  if c in b:
    b[c] = b[c] + d
  else:
    b[c] = d
print(b)
print(dict(sorted(b.items())))