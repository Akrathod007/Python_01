s = {11,23,45,111,1,2,3,3,4,5,6,7,1,2,3}
print(s)
print(type(s))
# print(s[0])

# s.add(234)
# s.add(456)
# print(s)
# for i in s:
#     print(i,end=" ")
# print()
# s.remove(44)
# s.discard(44)
s.pop()
s.pop()
# print(s)   

# m = {1,2,"Hi",(4,5,6)}
# print(m)

# n = {1,2,3,{"Name" : "Ansh","Age":21}}
# print(n)

s1 = {1,2,3}
s2 = {3,4,5}

# print(s1.union(s2))
# print(s1 | s2)
# print(s1.intersection(s2))
# print(s1 & s2)
# print(s1.difference(s2))
# print(s1 - s2)
# s1.symmetric_difference(s2)
# print(s1)
# print(s1.symmetric_difference(s2))
# print(s1 ^ s2)

# s1.intersection_update(s2)
# print(s1)
# s1.difference_update(s2)
# print(s1)

# s1.symmetric_difference_update(s2)
# print(s1)

m1 = {1,2,3,4}
m2 = {1,2}
m3 = {5,6,7}

# print(m1.issuperset(m2))
# print(m2.issuperset(m1))
# print(m2.issubset(m1))
# print(m1.issubset(m2))
# print(m1.isdisjoint(m3))

# m1.clear()
# print(type(m1))

# m4 = m3.copy()
# print(m4)
# m4.add(10)
# print(m3)
# print(m4)
# print(m3 == m4)


x = {1,2,3,11,23}
print(x)
x.update([2,3,4],(7,8))
print(x)

print(max(x))
print(min(x))
print(sum(x))
print(sorted(x))
print(len(x))
for i in x:
    print(i,end= " ")
