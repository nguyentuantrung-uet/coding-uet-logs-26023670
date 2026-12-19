s = list(input().strip())
n = len(s)
ans = "".join(s)
for i in range(n):
  for j in range(i + 1, n):
    if i == 0 and s[j] == '0':
      continue
    s[i], s[j] = s[j], s[i]
    current = "".join(s)
    if ans is None or current < ans:
      ans = current
    s[i], s[j] = s[j], s[i]
print(ans if ans is not None else "".join(s))