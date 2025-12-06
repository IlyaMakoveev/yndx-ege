from functools import lru_cache

@lru_cache(None)
def F(x, u1, u2, u3):
    if x > 25:
        return 0
    if x == 25:
        if (u1 and u2 and u3):
            return 1
        else:
            return 0
    return (F(x+1, True, u2, u3) + F(x+2, u1, True, u3) + F(x*2, u1, u2, True))

print(F(3, False, False, False))
