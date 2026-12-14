a,b = map(int,input().split())
tong = 0
if a<2:
  print("0")
else:
  for i in range(max(2,a),b+1):
    is_prime = True
    for j in range(2, int(i**0.5)+1):
      if i % j ==0:
        is_prime = False
        break
      if is_prime:
        tong+=i
  print(tong)