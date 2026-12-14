a = list(map(int,input().split()))
k = int(input())
b =[]
for i in range(len(a)):
  for j in range (i):
    if a[i]+a[j]==k:
      b.append(a[i],a[j])
print(b)
    