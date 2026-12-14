a= eval(input())
b = eval(input())
for c,d in a.items():
  c,d = items.split(":")
  if c in b:
    b[c] = b[c] + [d]
  else:
    b[c] = d
print(b)
