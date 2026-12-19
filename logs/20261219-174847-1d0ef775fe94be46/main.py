n = int(input())
arr = list(map(int, input().split()))
positions = [i for i in range(n) if arr[i] == 7]
if not positions:
  print("Not found")
else:
  positions.reverse()
  print(*positions)