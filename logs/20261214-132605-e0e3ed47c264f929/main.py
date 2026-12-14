def bubble_sort(arr:list,x:int ) -> int:
  for i in range (0,len(arr)):
    if arr[i] > arr[i+1]:
      arr[i], arr[i]+1 == arr[i+1],arr[i]
  return arr
arr = list(map(int,input().split()))
x = int(input())
print(bubble_sort(arr,x))