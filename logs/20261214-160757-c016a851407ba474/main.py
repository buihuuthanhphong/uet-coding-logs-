a = str(input().split())
c = str(input())
count = 0
for i in range(len(a)):
  if c in a :
    count+=1
print(count)