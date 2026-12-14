a = list(map(int,input().split()))
tang = True
giam = True
for i in range(len(a)-1):
  if a[i+1]<=a[i]:
    tang = False
  if a[i+1]>=a[i]:
    giam = False
if tang:
  print("Tang")
elif giam:
  print("Giam")
else:
  print("Vo danh")
    
