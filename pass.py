# day = int(input("Enter a Day"))

# match day:
#     case 1 : print("Mon")
#     case 2 : print("Tue")
#     case 3 : print("Wed")
#     case 4 : print("Thu")
#     case 5: print("Fri")
#     case 6 : print("Sat")
#     case 7 : print("Sun")
#     case _ : print("Invalid")

# month = int(input("Enter a month : "))

# match month:
#     case 1 | 3 | 5 | 7 | 8 | 10 | 12:
#         print("31 days")
#     case 4 | 6 | 9 | 11:
#         print("30 days")
#     case 2 :
#         print("28 or 29 days")
#     case _ :
#         print("Invalid Month")


num = 11

match num:
    case n if n%2 == 0:
        print(f"{n} is even")
    case n if n%2 == 1:
        print(f"{n} is odd")