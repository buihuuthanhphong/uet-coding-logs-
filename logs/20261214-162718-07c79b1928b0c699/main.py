n = int(input())
a = []
for i in range (n):
  b = input()
  a.append(b)
for i in range (n):
  if a[i] =="Nemo":
    name1=a[i-1] 
    name2=a[i+1] if i<n else name2=a[0]
print(f"{name1} and {name2}")