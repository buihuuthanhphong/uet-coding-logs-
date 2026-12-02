def Max_Of_Two(a: int, b: int) -> int:
  max=a
  if b> max:
    max = b
  return max


a, b = map(int, input().split())
print(Max_Of_Two(a, b))