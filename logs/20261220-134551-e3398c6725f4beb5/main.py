import json
a = json.loads(input())
b = []
for item in a:
  for x in item:
    b.append(x)
print(b)