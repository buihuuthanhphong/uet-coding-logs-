a = list(map(int,input().split()))
k = int(input())
n = len(a)
b = []
if n>0:
  k = k%n
  b= a[k:] + a[:k]
print(tuple(b))