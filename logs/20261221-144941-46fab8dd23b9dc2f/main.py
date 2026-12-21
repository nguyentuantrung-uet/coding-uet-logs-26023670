# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
n = int(input())
while n <= 0:
  n =int(input())
if n < 2:
  print("False")
else:
  is_Prime = True
  for i in range(2, int(n ** 0.5) + 1):
    if n % i == 0:
      is_Prime = False 
      break
print(is_Prime)

