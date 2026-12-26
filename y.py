import math
for r in range(1,8):
  a = r*r
  twist = math.sin(a)
  print(r, a, round(twist, 3))
