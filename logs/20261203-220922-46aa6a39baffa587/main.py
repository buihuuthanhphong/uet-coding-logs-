def fib(n: int) -> int:
  a,b =0,1
  if n ==0:
    return 0
  elif n==1:
    return 1
  else:
    a,b = b,a+b
    return b

n = int(input())
print(fib(n))