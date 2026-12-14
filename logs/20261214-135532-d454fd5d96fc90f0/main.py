a = list(map(int,input().split()))
x = int(input())
n = len(a)
count = 0
for i in range(len(a)):
  for j in range(i+1,len(a)):
    if a[i]+a[j]==x:
      count+=1
print(count)
    
