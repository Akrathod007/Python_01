f = open("text2.txt","r")

lines = f.readlines()
# print(lines)
max_name = ""
max_total = 0
for line in lines:
    con = line.strip().split()
    
    name = con[0]
    nubmers = con[1:]
    print(nubmers)
    total = 0
    for i in nubmers:
        total = total + int(i)
    print(name)
    print(total)
  
    if total > max_total:
        max_total = total
        max_name = name

f2 = open("output.txt","w")

f2.write(f"{max_name} : {max_total}")
f2.close()
f.close()