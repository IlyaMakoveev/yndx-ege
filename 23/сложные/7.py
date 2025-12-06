def F(x, i):
    if x % 2 == 0:
        cnt = 1
    else:
        cnt =  0
    if i == 3:
        return cnt
    return cnt + F(x + 1, i + 1) + F(x + 2, i + 1) + F(x * 3, i + 1)

print(F(4, 0))
