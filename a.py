print("Standard Math:")
for r in range(5, 0, -1):
  p = 100 / (r * r)
  print("R:", r, "P:", round(p, 1))
print("---")
print("The Torus Ground:")
s = 2.0
for r in range(5, 0, -1):
  p = 100 / (r * r + s)
  print("R:", r, "P:", round(p, 1))
