a = list(map(int,input().split()))
b = {}
for x in a:
  if x in b:
    b[x]+=1
  else:
    b[x] = 1
 c = 0
for x in b:
  if x +1 in b:
    d = b[x] + b[x+1]
    if d > c:
      c = d
print(c)