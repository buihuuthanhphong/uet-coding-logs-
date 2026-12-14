a= eval(input())
b = eval(input())
for c,d in a.items():
  c,d = item.split(":")
  if c in b:
    b[c] = b[c] + [d]
  else:
    b[c] = d
print(b)
