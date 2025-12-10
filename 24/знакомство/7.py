with open('24.txt', 'r') as file:
    s = file.read().strip()

n = len(s)
mx = 0


for start in range(n - 1):
    c = 0
    i = start
    cs = ''

    while i <= n - 2:
        if (s[i] == 'X' or s[i] == 'Z') and s[i + 1] == 'Y':
            c += 1
            cs += s[i] + s[i + 1]
            if 'XYZY' in cs:
                break
            i += 2 
        else:
            break 


    if 'XYZY' not in cs:
        mx = max(mx, c)

print(mx)
