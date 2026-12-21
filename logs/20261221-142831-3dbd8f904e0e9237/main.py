# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
n = int(input())
if n > 0:
  if n <= 1:
    print("False")
  if n % n == 0 :
    print("True")
  else:
    for i in range(2, int(n ** 0.5) + 1):
      if n % i == 0:
      print("False")

