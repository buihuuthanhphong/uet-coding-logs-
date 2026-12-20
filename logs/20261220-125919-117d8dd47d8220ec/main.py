def bubble_sort(arr:list):
  n = len(arr)
  for i in range (n):
    swap = False
    for j in range (n - i - 1):
      if arr[j]> arr[j+1]:
        arr[j],arr[j+1] = arr[j+1],arr[j]
        swap = True
      if swap == False:
        break
  return arr
arr =list(map(int,input().split()))
return(bubble_sort(arr))
