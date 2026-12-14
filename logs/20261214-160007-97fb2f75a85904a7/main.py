n,m = map(int,input().split())
a = input().split()
b = []
c = []
for i in range(0,n-m+1):
  for j in range(0,m):
    c.append(a[j])
    b.append(min(c))
print(*b)