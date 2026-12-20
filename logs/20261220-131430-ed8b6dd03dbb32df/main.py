
import json
a =json.loads(input())
odd = []
even = []
for i in range(len(a)):
  if a[i] %2 ==0:
    even.append(a[i])
  else:
    odd.append(a[i])
odd = sorted(odd, reverse = True)
even = sorted(even)
final = even + odd
print(final)
