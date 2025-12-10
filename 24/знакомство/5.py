with open('24.txt', 'r') as file:
    s = file.read().strip()

var = ['yandex', 'y4ndex', 'yand3x', 'y4nd3x']

mx = 0
n = len(s)

for start in range(n):
    c = 0
    i = start

    while i < n:
        m = False
        for word in var:
            if s.startswith(word, i):
                c += len(word)
                i += len(word)
                m = True
                break  
        if not m:
            for word in var:
                pc = 0
                while (i + pc < n and 
                        pc < len(word) and
                        s[i + pc] == word[pc]):
                    pc += 1
                if pc > 0:
                    c += pc
                    i += pc
                    m = True
                    break
            if m:
                break
        if not m:
            break

    mx = max(mx, c)

print(mx)
