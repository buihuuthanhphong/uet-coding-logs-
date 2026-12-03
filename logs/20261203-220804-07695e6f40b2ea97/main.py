def fib(n: int) -> int:
  if n ==0:
    return 0
  elif n==1:
    return 1
  else:
    fib(n)== fib(n-1) +fib(n-2)
    return fib(n)

n = int(input())
print(fib(n))