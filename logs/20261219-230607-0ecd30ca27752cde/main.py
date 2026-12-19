if nums:
  if total % len(nums) == 0:
    avg = total // len(nums)
  else:
    avg = round(total / len(nums), 2)
else:
  avg = 0