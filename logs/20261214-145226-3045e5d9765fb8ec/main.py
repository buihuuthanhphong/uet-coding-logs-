try:
  a = list(map(int,input().split()))
except EOFError:
  a= []
try:
  b = list(map(int,input().split()))
except EOFError:
  b = []
giao = []
for i in range (len(a)):
  for j in range (len(b)):
    if a[i] == b[j] and  a[i] not in giao:  
      giao.append(a[i])
print(giao)
  
