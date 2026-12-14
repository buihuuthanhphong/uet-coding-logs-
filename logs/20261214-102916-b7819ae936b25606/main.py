a = list(map(int,input().split()))
n = len(a)
b = []
k = int(input())
if n==0:
  b = ()
else:
  k = k%n
  b = a[k:] = a[:k]
print(tuple(b))