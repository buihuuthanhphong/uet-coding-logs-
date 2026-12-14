a = list(map(int,input().split()))
b = {}
for c in a:
  if c in b:
    b[c]+=1
  else:
    b[c]=1
maxx= max(b.values())
nhieu_nhat =[key for key, value in b.items() if value==maxx]     
print(min(nhieu_nhat))
