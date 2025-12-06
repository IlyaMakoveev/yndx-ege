def F(x, z8, n13):

    if x == 3:
        if z8 and not n13:
            return 1
        else:
            return 0
    if x < 1:
        return 0
    if n13:
        return 0
    
    k = 0
    u1 = z8 or (x == 8)
    u2 = n13 or (x == 13)

    p = x - 1
    k += F(p, u1, u2)

    p = x // 2
    k += F(p, u1, u2)
    
    p = x // 3
    k += F(p, u1, u2)

    return k

print(F(26, False, False))