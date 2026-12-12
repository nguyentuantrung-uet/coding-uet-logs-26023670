nums = [int(x) for x in input().split()]
ket_qua = []
for x in nums:
  if x not in ket_qua:
    ket_qua.append(x)
print(ket_qua)