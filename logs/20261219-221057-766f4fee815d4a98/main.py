items = []
for opt in ['A', 'B', 'C', 'D']:
  word = input().strip()
  items.append((word, opt))
items.sort()
ans = []
for word, opt in items:
  ans.append(opt)
print(" ".join(ans))