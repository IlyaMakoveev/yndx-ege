from functools import lru_cache

@lru_cache(None)
def F(x):
    if x > 15:
        return 0
    if x == 15:
        return 1
    return F(x+1) + F(x*2) + F(x*3)

res = 0
for start in range(2, 15, 2):
    res += F(start)

print(res)
