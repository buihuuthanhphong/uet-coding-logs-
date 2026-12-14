name = str(input())
sinh_nhat = int(input().split("-"))
nam_sinh = int(sinh_nhat[2])
current_year = int(input())
tuoi = current_year - nam_sinh
if tuoi<0:
  print(f"Calculated age is negative({tuoi})!")
else:
  a={'name':name,'age':tuoi}
  print(sinh_nhat)