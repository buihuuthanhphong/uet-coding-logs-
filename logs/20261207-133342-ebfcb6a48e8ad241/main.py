a = tuple(map(int,input().split()))
k = int(input())
for i in (len(a)):
  a[i] = a[i-k]
print(a)