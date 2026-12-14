a = list(map(int,input().split()))
k = int(input())
n = len(a)
b = []
if n>0:
  for i in range(0,len(a)):
    b.append(a[i-k])
  b = tuple(b)
  print(b)
else:
  b = a.copy()
  print(tuple(b))