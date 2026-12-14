def xuat_hien(arr:list):
  n = len(arr)
  a={}
  for c in arr:
    if c not in a:
      a[c] = c
    else:
      a[c]+=1
  lan_xuat_hien = max(a.values())
  b =[k for k,v in a.items() if v == lan_xuat_hien ]
  b = min(b)
  return f"{b} xuat hien nhieu nhat, som nhat, {lan_xuat_hien} lan"
arr = list(map(int,input().split()))
print(xuat_hien(arr))