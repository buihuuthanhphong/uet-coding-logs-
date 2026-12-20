a = list(map(int,input().split()))
b = list(map(int,input().split()))
if a[0] > a[-1]:
  a_descend = True
else:
  a_descend = False
if b[0] > b[-1]:
  b_descend = True
else:
  b_descend = False
c = []
i ,j = 0,0
if a_descend and b_descend:
  while i< len(a) and j < len(b):
    if a[i] >= b[j]:
      c.append(a[i])
      i+=1
    else:
      c.append(b[j])
      j+=1
else:
  while i< len(a) and j < len(b):
    if a[i] <= b[j]:
      c.append(a[i])
      i+=1
    else:
      c.append(b[j])
      j+=1
c.extend(a[i:])
c.extend(b[j:])
print(*c)
      
    