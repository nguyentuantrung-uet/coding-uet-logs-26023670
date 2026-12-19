def count_pairs(arr, x):
  count = 0
  n = len(arr)
  for i in range(n):
    for j in range(i + 1, n):
      if arr[i] + arr[j] == x:
        count += 1
  return count
arr = list(map(int, input().split()))
x = int(input())
print(count_pairs(arr, x))