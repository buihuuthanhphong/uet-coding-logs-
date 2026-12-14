a = list(map(int,input().split()))
tang = False
giam = False
vo_danh = False
for i in range(len(a)-1):
  if a[i+1]>a[i]:
    tang = True
  elif a[i+1]<a[i]:
    giam = True
  else:
    vo_danh = True
if tang:
  print("Tang")
elif giam:
  print("Giam")
else:
  print("Vo danh")
    
