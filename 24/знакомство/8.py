with open('24.txt', 'r') as file:
    s = file.read().strip()

left = 0
c = 0
mx = 0

for right in range(len(s)):
    if s[right] == 'T':
        c += 1


    while c > 100:
        if s[left] == 'T':
            c -= 1
        left += 1

    if c == 100:
        l = right - left + 1
        mx = max(mx, l)



print(mx)
