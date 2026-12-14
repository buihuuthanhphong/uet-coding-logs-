a,b,c =map(int,input().split())
if a+b <c or a+c<b or b+c<a or a<=0 or b<=0 or c<=0:
  print("Khong phai tam giac")
elif a==b==c:
  print("Tam giac deu")
elif a==b or b==c or c==a:
  print("Tam giac can")
else:
  print("Tam giac thuong")