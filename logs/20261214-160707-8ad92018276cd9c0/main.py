a = str(input().strip().split())
c = str(input())
count = 0
d = round(len(a)/len(c))
for i in range(d):
  if c in a :
    count+=1
print(count)