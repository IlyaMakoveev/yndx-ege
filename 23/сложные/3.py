import sys
sys.setrecursionlimit(100000)


def F(x, y):
  if x > y:
    return 0
  if ((x+2) == 40) or ((x+5) == 40) or ((x*2) == 40):
    return F(x+2, y) + F(x + 5, y)
  if x == y:
    return 1
  else:
    return F(x+2, y) + F(x + 5, y) + F(2*x, y)
    
print(F(8, 40))