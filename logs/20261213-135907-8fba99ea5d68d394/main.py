d = eval(input())
k = int(input())
new_d = {}
for key, val in d.items():
  if val > k:
    new_d[key] = val
print(new_d)