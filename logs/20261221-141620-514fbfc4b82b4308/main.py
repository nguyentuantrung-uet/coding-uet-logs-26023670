a = float(input())
b = float(input())
c = float(input())
delta = b ** 2 - 4 * a * c
import math
if a == 0:
  if b == 0:
    if c == 0:
      print("Vo so nghiem")
    else:
      print("Vo nghiem")
  else:
    x = - c / b
    print("Nghiem x =", f"{x:.2f}")
else:
  if delta < 0:
    print("Vo nghiem")
  elif delta == 0:
    x = (-b + math.sqrt(delta)) / (2 * a)
    print("Nghiem kep x = ", round(x, 2))
  elif delta > 0:
    x1 = (-b + math.sqrt(delta)) / (2 * a)
    x2 = (-b - math.sqrt(delta)) / (2 * a)
    if x1 > x2:
      x1, x2 = x2, x1
      print("Nghiem x1 =", f"{x1:.2f}" +", " + "x2 =", f"{x2:.2f}")
    elif x1 < x2:
      x1, x2 = x1, x2
      print("Nghiem x1 =", f"{x1:.2f}" +", " + "x2 =", f"{x2:.2f}")
  