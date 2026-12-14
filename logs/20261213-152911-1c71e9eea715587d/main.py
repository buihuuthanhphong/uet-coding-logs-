a = list(map(int,input().split()))
k = int(input())
n = len(a)
b = []
for i in range (0,n):
  for j in range (i+1,n):
    if (a[i] + a[j]) ==k:
      cap = (a[i], a[j])
      if cap not in b:
        b.append(cap)
print(sorted(b))
      
    
