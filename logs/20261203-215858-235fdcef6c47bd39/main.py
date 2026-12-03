def is_perfect_number(x:int) -> bool:
  count = 0
  for i in range (1,x):
    if n%i ==0:
      count+=i
  if count==x:
    return True
  else:
    return False
x = int(input())
print(is_perfect_number(x))