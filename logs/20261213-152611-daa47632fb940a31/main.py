a = list(input().split())
k = int(input())
n = len(a)
b = []
for i in range (0,n):
  for j in range (0,i):
    if (a[i] + a[j]) ==k:
      b.append(a[i],a[j])
print(sorted(b))
      
    
