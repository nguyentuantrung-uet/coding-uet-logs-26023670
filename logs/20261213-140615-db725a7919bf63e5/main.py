a = list(map(int, input().split()))
is_tang = True
is_giam = False
for i in range(len(a) - 1):
    if a[i] >= a[i + 1]:
      is_tang = False
    if a[i] <= a[i + 1]:
      is_giam = False
 if is_tang:
   ptint("Tang")
 elif is_giam:
   print("Giam")
 else:
   print("Vo danh")
    