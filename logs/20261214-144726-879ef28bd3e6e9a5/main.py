n = int(input())
a = []
for i in range (0,n):
  b=input().split()
  a.append(b)
x = int(input())
c={item[0]:int(item[1])for item in a}
d ={k:v for k,v in c.items() if v>x}
if len(d)==0:
  print("EMPTY")
else:
  for k,v in d.items():
    print(k,v)
print(b)