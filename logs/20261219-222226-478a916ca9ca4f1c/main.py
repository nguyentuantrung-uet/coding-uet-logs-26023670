arr = list(map(int, input().split()))
count = {}
for x in arr:
  count[x] = count.get(x, 0) + 1
deletions = 0
for x, freq in count.items():
  if freq > x:
    deletions += freq - x
  elif freq < x:
    deletions += freq
print(deletions)