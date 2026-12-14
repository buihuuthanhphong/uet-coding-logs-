a = list(map(int,input().split()))
b = []
c = 0
for i in range (0,len(a)):
  for j in range(i):
    c += a[j]
    b.append(c)
print(b)
