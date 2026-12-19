N = int(input())
T = int(input())
days = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if 1 <= T <= 12 and 1 <= N <= days[T - 1]:
  total_days = 0
  for i in range(T - 1):
    total_days += days[i]
  total_days += N
  print(total_days)
else:
  print("invalid")