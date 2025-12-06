def F(x, z32, n33):

    if x == 115:
        if z32 and not n33:
            return 1
        else:
            return 0
    if x < 1 or x > 115:
        return 0
    if n33:
        return 0
    
    k = 0

    u1 = z32 or (x == 32)
    u2 = n33 or (x == 33)

    p = x + 1
    k += F(p, u1, u2)

    p = x * 2
    k += F(p, u1, u2)

    p = x**2
    k += F(p, u1, u2)

    return k

print(F(8, False, False))