scar = [1, 0, 1, 0, 1]
noise = [0, 0, 1, 0, 0]
match = [1, 1, 1, 1, 1]
s = 0
n = 0
m = 0
for i in range(5):
  s = s + scar[i] * noise[i]
  n = n + scar[i] * match[i]
  m = m + scar[i] * scar[i]
print("Noise hits:", s)
print("Match hits:", n)
print("Echo:", m)
