def F(x, y):
    if x == y: 
        return 1

    
    if x < y: return 0

    return F(x - 2, y) + F(x - 5, y)

print(F(23, 2))
