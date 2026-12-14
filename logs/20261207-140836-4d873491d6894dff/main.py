a = list(map(int,input().split()))
b={'positives':0, 'negatives':0,'zeros':0}
for i in range(0,len(a)):
  if a[i]>0:
    d['positives'] = d['positives'] +1
  elif a[i]==0:
    d['zeros'] = d['zeros'] + 1
  else:
    d['negatives'] = d['negatives'] +1
print(b)