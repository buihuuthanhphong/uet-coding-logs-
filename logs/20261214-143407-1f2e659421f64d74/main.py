def sum_scores_by_course(records):
  a ={}
  for course,score in records:
    if course in a:
      a[course]+= score
    else:
      a[course]=score
  return a
b = input().split()
print(sum_scores_by_course(b))