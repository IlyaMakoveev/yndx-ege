res = set()
visited = set()

def F(x):
    if x >= 100 or x in visited:
        return
    visited.add(x)
    if x % 2 == 1:
        res.add(x)
    F(x + 3)
    F(x * 3)

F(10)
print(len(res))
