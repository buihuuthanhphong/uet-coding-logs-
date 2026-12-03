def is_isomorphic(a: str, b: str) -> bool:
  map_ab ={}
  map_ba ={}
  for i in range(len(a)):
    ca = a[i]
    cb=b[i]
    if ca in map_ab and map_ab[ca] !=cb:
      return False
    if cb in map_ba and map_ba[cb] !=ca:
      return False
    map_ab[ca] = cb
    map_ba[cb] = ca
  return True
      
a, b = input().split()
print(is_isomorphic(a, b))