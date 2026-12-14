n = int(input())
a = []
for i in range (0,n):
  b= input().split()
  a.append(b)
x = int(input())
c={a[i]:int(a[i+1])for i in range(0,n,2)}
d ={k:v for k,v in c.items() if v>x}
if len(d)==0:
  print("EMPTY")
else:
  for k,v in d.items():
    print(k,v)