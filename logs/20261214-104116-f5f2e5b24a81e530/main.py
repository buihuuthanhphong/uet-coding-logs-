a = input().split()
b = {}
for i in range(0, len(a) -1,2):
  key =a[i]
  value= a[i+1]
  b[value] = key
print(b)