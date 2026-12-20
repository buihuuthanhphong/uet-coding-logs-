a = input().strip()
k = int(input())
n = len(a)
if k>=n:
  print(a)
else:
  c = 0
  d =[]
  for i in range(k):
    end = n -k +i +1
    max = a[c]
    b = c
    for j in range (c,end):
      if a[j] > max:
        max = a[j]
        b = j
    d.append(max)
    c = b +1
e =d.split()
print(*e)
        

  
