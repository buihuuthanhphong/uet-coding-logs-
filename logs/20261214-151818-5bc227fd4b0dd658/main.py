a,b = map(int,input().split())
tong = 0
if a<2:
  print("0")
else:
  for i in range(a,b,2):
      if b%i !=0 and i%2 !=0:
        tong +=i
  print(tong)