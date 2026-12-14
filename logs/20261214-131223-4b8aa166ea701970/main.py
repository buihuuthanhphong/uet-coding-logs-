def binary_search(arr, left, right, target):
  left, right = 0, len(arr) -1
  while left <= right:
    mid = (left + right)//2
    if a[mid] == target:
      return mid
    elif a[mid] < target:
      left = mid +1
    else:
      right = mid-1
  return -1
arr = list(map(int,input().split()))
print (binary_search(arr,0,0,x))