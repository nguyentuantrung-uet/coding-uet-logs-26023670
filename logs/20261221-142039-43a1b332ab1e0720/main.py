# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
n = int(input())
if n <= 0:
  n = int(input())
  if n > 0:
    if n % n == 0 :
      print("True")
    else:
      print("False")

