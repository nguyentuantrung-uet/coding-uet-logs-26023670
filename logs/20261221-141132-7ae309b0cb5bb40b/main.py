# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
n = int(input())
if n > 0:
  for i in range(n, int(n ** 0.5) + 1):
    if n % i == 0:
      print("True")
    else:
      print("False")
