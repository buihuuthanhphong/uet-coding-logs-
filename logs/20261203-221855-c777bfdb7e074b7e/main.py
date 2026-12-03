def uses_only(word: str, available: str) -> bool:
  w = word.lower()
  avail = available.lower()
  for ch in w:
    if ch not in avail:
      return False
  return True
  

def uses_all(word: str, required: str) -> bool:
  w = word.lower()
  req= required.lower()
  for ch in req:
    if ch not in w:
      return False
  return True

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))