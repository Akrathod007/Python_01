# n = int(input("Enter a number : "))
# # 4
# flag = True

# for i in range(2,n):
#     if n % i == 0:
#         flag = False
#         break

# if flag == True:
#     print("Prime che")
# else:
#     print("prime nathi")


"""
 *****
 *****
 *****
 *****
 *****

  12345

1 1
2 01
3 101
4 0101
5 10101

 *
 **
 ***
 ****
 *****
"""

n = 5
for i in range(n, 0, -1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
