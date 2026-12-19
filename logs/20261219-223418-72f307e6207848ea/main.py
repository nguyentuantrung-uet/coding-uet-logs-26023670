a = list(map(int, input().split()))
b = list(map(int, input().split()))
is_asc = True
if len(a) > 1 and a[0] != a[-1]:
  is_asc = a[0] < a[-1]
elif len(b) > 1 and b[0] != b[-1]:
  is_asc = b[0] < b[-1]
i, j = 0, 0
res = []
while i < len(a) and j < len(b):
  if (is_asc and a[i] <= b[j]) or (not is_asc and a[i] >= b[j]):
    res.append(a[i])
    i += 1
  else:
    res.append(b[j])
    j += 1
res.extend(a[i:])
res.extend(b[j:])
print(*res)