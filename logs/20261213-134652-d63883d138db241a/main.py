s = input().strip("()")
chan = []
le = []
if s != "":
  for item in s.split(","):
    if item.strip() != "":
      so = int(item)
      if so % 2 == 0:
        chan.append(so)
      else:
        le.append(so)
print(tuple(chan))
print(tuple(le))