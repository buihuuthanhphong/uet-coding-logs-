def process_scores(data): 
  a = [v for k,v in data.items()]
  n = len(a)
  tong = 0
  for i in range(len(a)):
    tong+=a[i]
  dtb = round(tong/n,2) if n >0 else 0
  ten=[k for k,v in data.items() if v>dtb]
  return dtb,ten
  

data = eval(input())
print(process_scores(data))