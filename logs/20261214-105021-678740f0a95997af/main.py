a = list(map(int,input().split()))
b = []
for i in range (0,len(a)):
  c = 0
  for j in range(i):
    
    c += a[j]
  b.append(c)
print(b)
