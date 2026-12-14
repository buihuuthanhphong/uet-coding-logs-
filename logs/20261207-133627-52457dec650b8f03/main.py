a = tuple(map(int,input().split()))
k = int(input())
b = []
for i in range(0,len(a)-1):
  b.append(a[i-k])
print(b)