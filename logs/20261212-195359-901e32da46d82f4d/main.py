nums = [int(x) for x in input().split()]
k = int(input())
pairs = []
n = len(nums)
for i in range(n):
  for j in range(i + 1, n):
    if nums[i] + nums[j] == k:
      pairs.append((nums[i], nums[j]))
print(pairs)