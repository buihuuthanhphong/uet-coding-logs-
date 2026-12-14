n = int(input())
a = list(map(int,input().split()))
b = []
for i in range (n):
  if a[i]==7:
    b.append(pos.a[i])
if b:
  print(*sorted(b))
else:
  print("Not found")