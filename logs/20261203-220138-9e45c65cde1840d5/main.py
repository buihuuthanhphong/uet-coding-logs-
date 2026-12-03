def sum_of_digits(n: int) -> int:
  sum= 0
  while n>=1:
    sum = sum + n%10
    n = n//10
  return sum

n = int(input())
print(sum_of_digits(n))