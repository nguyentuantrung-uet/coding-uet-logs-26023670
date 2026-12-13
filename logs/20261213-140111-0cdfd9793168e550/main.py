items = input().split()
k = int(input())
new_d = {}
for i in range(0, len(items), 2):
  key = items[i]
  val = int(items[i + 1])
  if val > k:
    new_d[key] = val
print(new_d)