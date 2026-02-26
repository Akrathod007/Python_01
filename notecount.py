amt = int(input("Enter a Amount :"))
note500 = note100 = note50 = note20 = note10 = note5 = note2 = note1 = 0

if amt >= 500:
    note500 = amt // 500
    # 560 // 500 -> 1
    amt = amt - note500 * 500
    # 560 -  1 * 500
    # 560 - 500 = 60
if amt >= 100:
    note100 = amt // 100
    amt = amt - note100 * 100
if amt >= 50:
    note50 = amt // 50
    amt = amt - note50 * 50
if amt >= 20:
    note20 = amt // 20
    amt = amt - note20 * 20
if amt >= 10:
    note10 = amt // 10
    amt = amt - note10 * 10
if amt >= 5:
    note5 = amt // 5
    amt = amt - note5 * 5
if amt >= 2:
    note2 = amt // 2
    amt = amt - note2 * 2
if amt >= 1:
    note1 = amt // 1
    amt = amt - note1 * 1

print("Note500 : ",note500)
print("Note100 : ",note100)
print("Note50 : ",note50)
print("Note20 : ",note20)
print("Note10 : ",note10)
print("Note5 : ",note5)
print("Note2 : ",note2)
print("Note1 : ",note1)


 