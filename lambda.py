# sub = lambda a,b : a - b

# print(sub(10,5))

# check = lambda n : "Even" if n % 2 == 0 else "Odd"
# print(check(7))
# print(check(8))


# check = lambda m : "Positive" if m > 0 else "Negative" if m < 0 else "Zero"

# print(check(10))
# print(check(-10))
# print(check(0))


# login = lambda usr,pwd : (
#     "Admin Login" if usr == "Admin" and pwd == "007" else
#     "User Login" if usr == "Ansh" and pwd == "111" else
#     "Invalid Login"
# )

# print(login("Admin","007"))
# print(login("Ansh","111"))
# print(login("Raj","117"))


# nums = [1,2,3,4]

# result = list(map(lambda x : x * 2,nums))
# print(result)

# print(result(nums))

# fruit = ["Apple","Kiwi","Orange","Banana","Mango"]

# upper = list(map(lambda f:f.upper(),fruit))
# print(upper)



# nums = [1,2,3,4,5,6,7,8,9,10]

# even = list(filter(lambda x : x % 2 == 0,nums))
# print(even)


from functools import reduce
# import functools as ft
# nums = [1,2,3,4]

# result = ft.reduce(lambda a,b : a * b,nums)
# print(result)

# print(dir(ft))



nums = [1,2,3,4,5,6,7,8,9,10]

even = list(filter(lambda x : x % 2 == 0,nums))
print(even)

square = list(map(lambda x : x * x,even))
print(square)

mul_all = reduce(lambda a,b : a if a > b else b,square)
print(mul_all)