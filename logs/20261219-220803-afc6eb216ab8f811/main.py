nums = eval(input())
m = int(input())
max_mod = 0
for i in range(len(nums)):
  current_sum = 0
  for j in range(i, len(nums)):
    current_sum = (current_sum + nums[j]) % m
    if current_sum > max_mod:
      max_mod = current_sum
print(max_mod)