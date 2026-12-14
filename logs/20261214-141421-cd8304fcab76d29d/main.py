a= input().split()
x = int(input())
b={a[i]:int(a[i+1])for i in range(0,len(a),2)}
lon_hon =[v for k,v in b.items() if v>k]
for i in range(len(b)):
  for j in range(len(lon_hon)):
    if b[i] != lon_hon[j]:
      del b[i]
print(b)