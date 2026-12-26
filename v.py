door = 100.0
for p in range(1,11):
  door = door - 9
  s = 1.0 if door > 50 else door/50.
  print(p, '#'*int(s*40))
