a = 30
b = 20
c = 20

if a == b and b == c and a == c:
    print("All are equals")
elif a == b and a != c:
    if a > c:
        print("a and b are equal and grether than c")
    else:
        print("c is bigger than a and b")
elif b == c and b != a:
    if b > a:
        print("b and c are equal and grether than a")
    else:
        print("a is bigger than b and c")
elif a == c and a != b:
    if a > b:
        print("a and c are equal and grether than b")
    else:
        print("b is bigger than a and c")
else: 
    if a>b and a>c:
        print("a is bigger")
    elif b>c and b>a:
        print("b is bigger")
    else:
        print("c is bigger")


'''
    amt = 560
    note500 = 
'''