with open('24.txt', 'r') as file:
    s = file.read()

mx = 0  
c = ''  

for ch in s:
    if ch.isdigit(): 
        c += ch  
    else:  
        if c: 

            if c[-1] in '02468':
                n = int(c)
                if n > mx:
                    mx = n

            c = ''


if c:
    if c[-1] in '02468':
        n = int(c)
        if n > mx:
            mx = n

print(mx)
