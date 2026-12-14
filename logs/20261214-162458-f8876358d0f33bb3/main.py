n = int(input())
a = []
for i in range (n):
  b = input()
  a.append(b)
for name in a:
  if name == "Nemo":
    name1= a[name-1]
    name2=a[name+1]
