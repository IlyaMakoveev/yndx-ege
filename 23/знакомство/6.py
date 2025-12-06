def F(x, z23, n50):

    if x == 89:
        if z23 and not n50:
            return 1
        else:
            return 0
    if x < 1 or x > 89:
        return 0
    if n50:
        return 0
    
    k = 0

    u1 = z23 or (x == 23)
    u2 = n50 or (x == 50)

    p = x + 3
    k += F(p, u1, u2)

    p = 2 * x + 1
    k += F(p, u1, u2)

    n3 = ((x//3) + 1) * 3
    if 3 > x:
        k += F(n3, u1, u2)

    return k

print(F(5, False, False))