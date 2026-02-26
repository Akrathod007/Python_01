# def add(a,b,*args):
#     print("a : ",a)
#     print("b : ",b)
#     print(args)
#     print(sum(args))

# add(10,20,30,40,50)

def data(a,b,*args,**kwargs):
    # print(kwargs["state"])
    print("a : ",a)
    print("b : ",b)
    print(args)
    for k,v in kwargs.items():
        print(k," : ",v)
data(10,20,40,50,60,name = "Raju",age = 21,state = "Guj")
# a = (10,)
# print(a)


def printData(*args):
    print(args)
li = [1,2,3,4,5]

printData(*li)


def printData2(**kwargs):
    print(kwargs)

data = {"name" : "Kaju","age":2,"Salaey":1200000}

printData2(**data)