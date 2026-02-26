# l1 = [1,2,3,4,5,7]

# l2 = []
# l2.append(12)
# l2.append(34)
# l2.append(100)
# print(l2)

# print(len(l2))

# for i in l2:
#     print(i)


# nums = [1,2,3,4,5,6,7,8,9,10]
# # even = 5
# # odd = 5
12,
# evenSum = 0
# oddSum = 0

# sum = 0

# for i in nums:
#     sum += i

# print("Sum is",sum)
# print("Average is",sum/len(nums))



nums = [23,35,24,67,88,90,34,45,11,44]

evenSum = 0
oddSum = 0
evenCount = 0
oddCount = 0

for i in nums:
    if i % 2 == 0:
        evenSum = evenSum + i
        evenCount = evenCount + 1
    else:
        oddSum = oddSum + i
        oddCount = oddCount + 1

print("Even Sum is",evenSum)
print("Odd Sum is",oddSum)
print("Even count is",evenCount)
print("Odd count is",oddCount)