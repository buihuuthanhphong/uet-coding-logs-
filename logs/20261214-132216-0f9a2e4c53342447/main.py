def count_occurrences(arr: list, x: int) -> int:
  count = 0
  for c in arr:
    if arr[c] ==x:
      count+=1
  return count
  arr = list(map(int,input().split()))
  x = int(input())
  print(count_occurrences(arr,x))