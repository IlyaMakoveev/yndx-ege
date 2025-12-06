def F(x, z73, n81):

    if x == 89:
        if z73 and not n81:
            return 1
        else:
            return 0
    if x < 1 or x > 89:
        return 0
    if n81:
        return 0
    
    k = 0

    u1 = z73 or (x == 73)
    u2 = n81 or (x == 81)

    p = x + int(str(x)[0])
    k += F(p, u1, u2)

    p = x + 3
    k += F(p, u1, u2)

    p = 2 * x - 1
    k += F(p, u1, u2)

    return k

print(F(42, False, False))