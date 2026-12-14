a = list((input().split()))
b= {}
for c in a:
  if c not in b:
    b[c]= 1
  else:
    b[c]+=1
print(b)