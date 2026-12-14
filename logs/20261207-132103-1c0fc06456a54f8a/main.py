a = list(map(int,input().split()))
b =[]
for c in a:
  if c not in b:
    b.append(a)
  else:
    break
print(b)