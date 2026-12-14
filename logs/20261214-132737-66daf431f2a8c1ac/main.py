def bubble_sort(arr:list ) -> int:
  for i in range (0,len(arr)-1):
    for j in range(len(arr)-1-i):
      if arr[j] > arr[j+1]:
        arr[j], arr[j]+1 == arr[j+1],arr[j]
  return arr
arr = list(map(int,input().split()))
print(bubble_sort(arr))