nums = input().split()
k = int(input())
total = 0
for num in nums:
  if len(num) == k:
    total += int(num)
print(total)