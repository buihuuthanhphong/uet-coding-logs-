def sum_scores_by_course(records):
  a ={}
  for course,score in records:
    if course in a:
      a[course]+= score
    else:
      a[course]=score
  return a
n = int(input())
records = []
for i in range(0,n):
  a = input().split()
  b = ((a[0]),int(a[1]))
  records.append(b)
kq = sum_scores_by_course(records)
for k,v in kq.items():
  print(k,v)