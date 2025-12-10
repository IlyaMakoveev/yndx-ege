with open('24.txt', 'r') as file:
    s = file.read().strip()

mx = 0
n = len(s)
    
for i in range(n):
    vc = 0
    c = 1
    
    if s[i] in 'AEIOUY':
        vc += 1
        
    for end in range(i + 1, n):
        if s[end] < s[end - 1]:
            break
            
        if s[end] in 'AEIOUY':
            vc += 1
            if vc > 1:
                break
            
        c += 1

    mx = max(mx, c)

print(mx)
