def swap(a, b) -> (int, int):
  c=b
  b=a
  a=c
  return(a,b)
  

x, y = map(int, input().split())
x, y = swap(x, y)
print(x, y)