def binary_search(arr,left,right,target):
  left, right = 0, len(arr)-1
  while left <= right:
    mid = (left + right)//2
    if arr[mid] == target:
      return mid
    elif arr[mid] < target:
      left = mid +1
    else:
      right = mid-1
  return -1
  mid+=1
arr = list(map(int,input().split()))
x = int(input())
print (binary_search(arr,0,len(arr)-1,x))