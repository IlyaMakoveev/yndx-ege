from itertools import product

l = list(product('12', repeat=5))
k = []
for i in range(len(l)):
  c = 2
  for j in range(5):
    if l[i][j] == '1':
      c += 4
    if l[i][j] == '2':
      c *= 2
  if k.count(c) == 0:
    k.append(c)

print(len(k))