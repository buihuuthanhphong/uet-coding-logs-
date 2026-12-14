def process_scores(data): 
  a = [v for k,v in data]
  n = len(a)
  tong = 0
  for i in range(len(a)):
    tong+=a[i]
  dtb = round(tong/n,2) if n >0 else 0
  ten=sorted([k for k,v in data if v>=dtb])
  return {dtb:.2f},ten
  

data = eval(input())
print(process_scores(data))