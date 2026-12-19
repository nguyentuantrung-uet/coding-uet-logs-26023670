raw = input().strip()
has_brackets = raw.startswith('[')
cleaned = raw.replace('[', '').replace(']', '').replace(',', ' ')
nums = list(map(int, cleaned.split()))
evens = sorted([x for x in nums if x % 2 == 0])
odds = sorted([x for x in nums if x % 2 != 0], reverse = True)
result = evens + odds
if has_brackets:
  print(result)
else:
  print(*result)