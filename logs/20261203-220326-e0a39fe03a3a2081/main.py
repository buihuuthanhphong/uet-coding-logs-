def index_of_k(arr, k) -> int:
  for i in range(1,len(arr)):
    if arr[i] ==k:
      return k
    else:
      return -1
if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print (index_of_k(arr, k))