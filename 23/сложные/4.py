import sys
sys.setrecursionlimit(100000)

def F(x, y, c):
    if x == 27 or c > 15:
        return 0
    if x == y:
        return 1
    if x > y:
        return 0
    return F(x + 2, y, c + 1) + F(x * 3, y, c + 1) + F(x ** 3, y, c + 1)

print(F(3, 125, 0))
