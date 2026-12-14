a = list(map(int,input().split()))
n = len(a)
b = []
k = int(input())
if k >=2:
  k = k% n
for i in range (len(a)):
  b = a[:k] = a[k:]
print(tuple(b))
  