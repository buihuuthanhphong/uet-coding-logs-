n,m = map(int,input().split())
a = list(map(int,input().split()))
b = []
for i in range(0,n-m+1):
  c = []
  for j in range(0,m):
    c.append(a[i+j])
  b.append(min(c))
print(*b)