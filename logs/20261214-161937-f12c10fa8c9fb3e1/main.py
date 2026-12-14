n = int(input())
a = list(map(int,input().split()))
b = []
for i in range (n):
  if a[i]==7:
    b.append(i)
if b:
  print(*(sorted(b, reverse = True)))
else:
  print("Not found")