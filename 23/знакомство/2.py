def F(x,y, n33, z35):
    if x > y:
        return 0
    if x == z35:
        return 0
    if x == y:
        if n33:
            return 1
        else:
            return 0
    
    k = 0

    p = x + 1
    nn33 = n33 or (p == 33)
    k += F(p, y, nn33, z35)

    p = x + 2
    nn33 = n33 or (p == 33)
    k += F(p, y, nn33, z35)

    p = x + 4
    nn33 = n33 or (p == 33)
    k += F(p, y, nn33, z35)

    return k

print(F(24, 42, False, 35))