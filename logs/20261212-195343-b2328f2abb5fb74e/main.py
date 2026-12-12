items = input().split()
d = {}
for item in items:
  key, val = item.split(":",1)
  if key not in d:
    d[key] = [val]
  else:
    d[key].append(val)
print(d)