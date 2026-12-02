def factorial(n: int) -> int:
  s=1
  if n ==0:
    return 1
  for i in range(1,n+1):
    s*=i
  return s

n = int(input())
print(factorial(n))