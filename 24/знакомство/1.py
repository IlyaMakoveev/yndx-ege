with open('24.txt', 'r') as file:
    s = file.read().strip()



mx = 0    
c = 0 

for i in range(len(s)):
    if i == 0:
        c = 1
    else:
        x1i = s[i - 1]
        xi = s[i]

        if x1i in 'ABC' and xi in 'ABC':
            c = 1  
        else:
            c += 1
    
    mx = max(mx, c)

print(mx)
