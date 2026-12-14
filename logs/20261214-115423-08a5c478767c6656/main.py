a = list(map(int,input().split()))
b = list(map(int,input().split()))
giao = []
for i in range (len(a)):
  for j in range (len(b)):
    if a[i] == b[j]:
      if a[i] not in giao:
        giao.append(a[i])
print(giao)
  
