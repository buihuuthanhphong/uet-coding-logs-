a = input().strip()
k = int(input())
n = len(a)
b = n - k
c = []
for ch in a:
  while b and c >0 and c[-1] <ch:
    c.pop()
    b = b-1
    c.append(ch)
    print(c[:k])