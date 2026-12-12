nums = [int(x) for x in input().split()]
tong = 0
ket_qua = []
for x in nums:
  tong += x
  ket_qua.append(tong)
print(ket_qua)