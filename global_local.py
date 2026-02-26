# Local Variable

# def show():
#     x = 10
#     print(x)
    
# show()
# print(x)


# Global Variable

# x = 10

# def show():
#     print("Inside Fun : ",x)
    
# show()

# print("Outside Fun :",x)


# If a variable is assigned inside a function, Python treats it as LOCAL by default.


# x = 10

# def change():
#     x = x + 5
    
#     print(x)

# change()
# print(x)



# global Keyword : Purpose : Used to modify a global variable inside a function.


# x = 10

# def change():
#     global x
    
#     x = x + 10     
#     print(x)
    
# change()
# print(x)


# Local and Global with Same Name :

x = 100

def demo():
    x = 50     # Local variable
    print(x)

demo()
print(x)