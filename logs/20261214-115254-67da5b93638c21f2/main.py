a = list(map(int,input().split()))
b = list(map(int,input().split()))
giao = []
n = len(a)
if len(b)>n:
  n = len(a)
else:
  n = len(b)
if n ==0:
  print("[]")
  end
for i in range (n):
  for j in range (n):
    if a[i] == b[j]:
      if a[i] not in giao:
        giao.append(a[i])
print(giao)
  
