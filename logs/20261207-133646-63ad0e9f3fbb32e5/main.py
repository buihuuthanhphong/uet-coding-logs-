a = tuple(map(int,input().split()))
k = int(input())
b = []
for i in range(0,len(a)):
  b.append(a[i-k])
b = tuple(b)
print(b)