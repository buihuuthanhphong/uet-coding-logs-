a = list(map(int,input().split()))
b =  {'positives': 0, 'negatives': 0, 'zeros': 0}
for i in range (len(a)):
  if a[i]>0:
    b['positives']+=1
  elif a[i] <0:
    b['negatives']+=1
  else:
    b['zeros']+=1
print(b)
    
    