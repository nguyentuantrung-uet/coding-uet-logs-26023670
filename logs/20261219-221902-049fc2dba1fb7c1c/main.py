arr = list(map(int, input().split()))
count = {}
for x in arr:
  count[x] = count.get(x, 0) + 1
max_len = 0
for x in count:
  if x + 1 in count:
    max_len = max(max_len, count[x] + count[x + 1])
print(max_len)