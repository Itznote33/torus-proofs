for p in range(0,13):
  a=100-9*p
  b=100*0.9**p
  c=100-6*p-2*p*(p-1)
  print(p, max(0,a), round(max(0.0,b),1), max(0,c))
