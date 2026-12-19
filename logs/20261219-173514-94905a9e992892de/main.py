def find_most_frequent(arr):
  counts = {}
  for item in arr:
    if item in counts:
      counts[item] += 1
    else:
      counts[item] = 1
  max_count = 0
  most_frequent_item = None
  for item, count in counts.items():
    if count > max_count:
      max_count = count
      most_frequent_item = item
  return most_frequent_item, max_count
arr = list(map(int, input().split()))
if arr:
  val, freq = find_most_frequent(arr)
  print(f"{val} xuat hien nhieu nhat, som nhat, {freq} lan")