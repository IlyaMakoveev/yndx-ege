def F(x, z73):

    if x == 24:
        if z73:
            return 1
        else:
            return 0
    if x < 1:
        return 0
    
    k = 0

    u1 = z73 or (x == 73)

    if x >= 5:
        p = x - 5
        k += F(p, u1)

    if x % 3 != 0:
        p = x - (x % 3)
        k += F(p, u1)
    else:
        p = x // 3
        k += F(p, u1)

    return k

print(F(103, False))