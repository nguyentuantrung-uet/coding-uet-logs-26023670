s = input()
nums = []
curr = ""
for ch in s:
  if ch.isdigit():
    curr += ch
  else:
    if curr != "":
      nums.append(int(curr))
      curr = ""
if curr != "":
  nums.append(int(curr()))
total = sum(nums)
avg = total / len(nums) if nums else 0
print(total, round(avg, 2))