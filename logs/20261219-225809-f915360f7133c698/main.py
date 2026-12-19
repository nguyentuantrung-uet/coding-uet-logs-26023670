s = input().strip()
balance = 0
valid = True
for ch in s:
  if ch == '(':
    balance += 1
  elif ch == ')':
    balance -= 1
  if balance < 0:
    valid = False
    break
if valid and balance == 0:
  print("Yes")
else:
  print("No")