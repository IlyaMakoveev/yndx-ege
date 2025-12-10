with open('24.txt', 'r') as file:
    s = file.readline().strip()

mx = 0
c = 0

i = 0
while i < len(s) - 1:
    pair = s[i:i+2]
    
    if pair == 'AB' or pair == 'CB':
        c += 1
        i += 2
    else:
        mx = max(mx, c)
        c = 0
        i += 1  
mx = max(mx, c)

print(mx)
