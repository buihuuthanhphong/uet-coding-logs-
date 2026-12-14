a = list(map(int,input().split()))
b= []
c = []
for i in range (len(a)):
  if a[i]%2:
    b.append(a[i])
  else:
    c.append(a[i])
print(tuple(c))
print(tuple(b))