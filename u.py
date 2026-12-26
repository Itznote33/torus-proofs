for b in range(5,100,5):
  s = 0 if b < 20 else b/100.0
  print(b, '#'*int(s*60))
