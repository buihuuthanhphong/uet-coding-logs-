a = list(map(int,input().split()))
k = int(input())
b =[]
for i in range(len(a)):
  for j in range (i):
    if a[i]+a[j]==k:
      c = tuple(sorted((a[i],a[j])))
      b.append(c)
print((sorted(b)))
    