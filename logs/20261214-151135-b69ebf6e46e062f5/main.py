def fib(n: int) -> int:
  if n==0:
    return 0
  elif n==1 or n==2:
    return 1
  else:
    for i in range(2,n):
      a=1
      b=1
      a,b = b,a+b
    return b
    

n = int(input())
print(fib(n))