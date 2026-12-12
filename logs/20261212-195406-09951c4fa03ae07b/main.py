tokens = input().split()
orig_dict = {}
for i in range(0, len(tokens) - 1, 2):
  key = tokens[i]
  val = tokens[i + 1]
  orig_dict[key] = val
rev_dict = {}
for k, v in orig_dict.items():
  rev_dict[v] = k
print(rev_dict)