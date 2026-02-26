# Feature 1: Assign Function to Variable

# def greet():
#     print("Hello")

# x = greet      # No ()
# x()


# Feature 2: Pass Function as Argument

# def greet():
#     print("Namaste")

# def call_func(func):
#     func()

# call_func(greet)


# Feature 3: Return Function from Function

# def outer():
#     def inner():
#         print("Inner function")
#     return inner

# f = outer()
# f()



# Feature 4: Store Function in Data Structure

# def add(a, b):
#     return a + b

# def sub(a, b):
#     return a - b

# ops = [add, sub]

# print(ops[0](10, 5))
# print(ops[1](10, 5))


# Nested Function

# def outer():
#     print("Outer function")

#     def inner():
#         print("Inner function")

#     inner()

# outer()



# Example : Accessing Outer Function Variable

# def outer():
#     x = 10
#     print("Outer Fun :",x)

#     def inner():
       
#         x = x + 10
#         print("Inner Fun :",x)

#     inner()

# outer()



# nonlocal Keyword (For Nested Functions)

# Used when:

# Variable is not global
# Variable is in outer function
# Want to modify it inside inner function


def outer():
    x = 10

    def inner():
        nonlocal x
        x = x + 5
        print("Inner:", x)

    inner()
    print("Outer:", x)

outer()