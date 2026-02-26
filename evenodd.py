# def evenOdd(no):
#     if no // 2 * 2 == no:
#         print("Even")
#     else:
#         print("Odd")

'''
5 -> 00000101
4 -> 00000100
1 -> 00000001
--------------
     00000000

'''
# a = int(input("Enter a number : "))
# evenOdd(a)


# def msg(name = "Shinchan"):
#     print("Hello",name)

# n = input("Enter a name : ")
# msg(n)
# msg()


# def printList(li):
#     print(li)
#     print(sum(li))
#     print("Avg :",sum(li) / len(li))

# l1 = [1,2,3,4,5,6]
# printList(l1)


# def scanList():
#     li = []
#     no = 0
#     while no != -1:
#         no = int(input("Enter a number or -1 for exit : "))
#         if(no != -1):
#             li.append(no)

#     # print(li)
#     return li


# a = scanList()
# print("a :",a)



# def arithmetic(a,b):
#     return a+b,a-b,a*b,a/b,a//b,a%b,a**b


# l,m,n,o,p,q,r = arithmetic(20,10)

# print(l)
# print(m)
# print(n)
# print(o)
# print(p)
# print(q)
# print(r)


# x = 10,20


def data():
    return (1,2,3),[4,5,6],{7,8,9},{"Name" : "Doremon","age":1,"color":"Blue"}

x,y,z,d = data()
print(x,y,z,d)
print(d["Name"])