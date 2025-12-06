import sys
sys.setrecursionlimit(100000)


def F(x, y):
  if x < y or x == 42:
    return 0
  if x == y:
    return 1
  else:
    return F(x-1, y) + F(x//3, y) + F(x//4, y)
print(F(2025, 250)*F(250, 25))