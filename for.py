# for i in range(1,11):
#     print(i)

# print("----------------------------")
# for i in range(1,26,3):
#     print(i)

# print("----------------------------")

# for i in range(10,0,-1):
#     print(i)

# print("----------------------------")

# num = 1
# while num <= 10:
#     print(num)
#     num+=1 #num = num + 1

# print("--------------break---------------")

# for i in range(1,11):
#     if i == 6:
#         break
#     print(i)

# print("--------------Continue---------------")

# for i in range(1,11):
#     if i == 6:
#         continue
#     print(i)

# for i in range(1,11):
#     pass
#     print("i: ",i)
# print("Loops Finished")


# for i in range(11):
#     print("i : ",i)
# else:
#     print("loop finished")


# while True:
#     s = input("Enter a name or stop for exit :")
#     if s == "stop":
#         break
#     print(f"Hello, {s}")


# name = "Doremon"

# for i in name:
#     print(i)

# for i in range(len(name)):
#     print(name[i])

'''
for i in range(1,5): #i = 1 -> 2 -> 3
    for j in range(1,3): #j= 1 2
        print(f"{i} : {j}")
'''
# for i in range(5,1,-2):
#     print(i)

print("Namaste",end="😂")
print("Duniya")

name = "Krisha"

for i in range(len(name)):
    if name[i] == name[len(name)-1]:
        print(name[i])
        break
    print(name[i],end="-")
    


s = "Doremon"
print(s[1:])