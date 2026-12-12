t = tuple(int(x) for x in input().split())
k = int(input())
if len(t) == 0:
  print(())
else:
  k = k % len(t)
  rotated = t[k:] + t[:k]
  print(rotated)