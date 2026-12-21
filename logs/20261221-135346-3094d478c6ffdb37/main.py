a = float(input())
b = float(input())
c = float(input())
delta = b ** 2 - 4 * a * c
if a == 0:
  if b == 0:
    if c == 0:
      print("Vo so nghiem")
    else:
      print("Vo nghiem")
  else:
    x = - c / b
    print(f"{x:.2f}")
else:
  if delta < 0:
    print("Vo nghiem")
  

  
  