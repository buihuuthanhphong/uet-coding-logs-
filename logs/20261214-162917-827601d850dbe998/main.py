n = int(input().strip())
a = []
name1 = ""
name2= ""
for i in range (n):
  b = input().strip()
  a.append(b)
for i in range (n):
  if a[i] =="Nemo":
    name1=a[i-1] 
    name2=a[i+1] if i<n-1 else a[0]
print(f"{name1} and {name2}")