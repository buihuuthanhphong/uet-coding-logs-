import json
nums = json.loads(input())
n = len(nums)
counted = []
for i in range(n):
  count=0
  for j in range (i,n):
    if a[i] >a[j]:
      count+=1
  counted.append(count)
print(counted)