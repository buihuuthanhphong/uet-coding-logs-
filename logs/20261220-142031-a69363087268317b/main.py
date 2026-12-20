n = list(map(int,(input().split())))
k = int(input())
tong= 0
for x in n:
  chu_so = len(str(x))
  if chu_so ==k:
    tong+=x
print(tong)