n = map(int, input().split())
chan = []
le = []
for x in n:
   if x % 2 == 0:
     chan.append(x)
   else:
     le.append(x)
print(tuple(chan))
print(tuple(le))