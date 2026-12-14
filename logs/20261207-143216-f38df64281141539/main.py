a = eval(input().split())
b = eval(input().split())
for item in a:
  c,d = item.split(":")
  if c in b:
    b[c] = b[c] + d
  else:
    b[c] = [d]
print(b)
    