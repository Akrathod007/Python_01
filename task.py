l = [0,1,0,2,3,0]
m = []

for i in l:
    if i != 0:
        m.append(i)

zero = l.count(0)

for _ in range(zero):
    m.append(0)

print(m)
