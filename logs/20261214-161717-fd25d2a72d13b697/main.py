n = int(input())
a = list(map(int,input().split()))
b = []
for i in range (n):
  if a[i]==7:
    b.append(i)
c = sorted(b)
if b:
  print(*c)
else:
  print("Not found")