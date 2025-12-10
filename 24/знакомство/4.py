with open('24.txt', 'r') as file:
    s = file.read().strip()

mx = 0
c = 0


i = 0
while i <= len(s) - 3:
    tr = s[i:i+3]
    
    if tr == 'ABA' or tr == 'BAB':
        c += 1
        i += 3
    else:
        c = 0
        i += 1

    mx = max(mx, c)

print(mx)
