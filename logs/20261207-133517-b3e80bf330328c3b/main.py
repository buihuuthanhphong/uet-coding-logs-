a = tuple(map(int,input().split()))
k = int(input())
for i in range(0,len(a)):
  a[i] = a[i-k]
print(a)