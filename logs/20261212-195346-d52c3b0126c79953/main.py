nums = [int(x) for x in input().split()]
counts = {
  "positives": 0,
  "negatives": 0,
  "zeros": 0,
}
for x in nums:
  if x > 0:
    counts["positives"] += 1
  elif x < 0:
    counts["negatives"] += 1
  else:
    counts["zeros"] += 1
print(counts)