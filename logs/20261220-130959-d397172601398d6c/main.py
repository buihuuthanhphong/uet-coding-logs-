def bubble_sort(arr:list):
  n = len(arr)
  for i in range (n):
    for j in range (n - i - 1):
      if arr[j]> arr[j+1]:
        arr[j],arr[j+1] = arr[j+1],arr[j]
  
  return arr
a = list(map(int,input().split()))
odd = []
even = []
for i in range(len(a)):
  if a[i] %2 ==0:
    even.append(a[i])
  else:
    odd.append(a[i])
odd = bubble_sort(odd)
even = bubble_sort(even)
final = odd + even
print(final)
