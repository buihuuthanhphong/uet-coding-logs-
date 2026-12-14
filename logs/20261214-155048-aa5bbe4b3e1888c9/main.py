def process_scores(data): 
  a = [v for k,v in data]
  n = len(a)
  tong = 0
  for i in range(len(a)):
    tong+=a[i]
  dtb = round(tong/n,2) if n >0 else 0
  ten=sorted([k for k,v in data if v>=dtb])
  return dtb,ten
  

data = eval(input())
dtb, ten = process_scores(data)
ten2= ", ".join(f'"{name}"' for name in ten)
print(f"({dtb:.1f}, [{ten2})]")