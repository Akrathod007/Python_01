import datetime as dt

today = dt.date.today()
print(today)

n = dt.datetime.now()
print(n)

d = dt.date(2026, 5, 9)
print(d)

# print("Year :", today.year)
# print("Month :", today.month)
# print("Day :", today.day)

# print(today.strftime("%d | %m | %Y | %y"))
# print(today.strftime("%A | %a"))
# print(today.strftime("%B | %b"))
# print(n.strftime("%H | %I | %p"))
# print(n.strftime("%H : %M : %S, %f"))
# print(n.strftime("%j"))
# print(today.strftime("%U %W"))
# print(n.strftime("%c"))
# print(n.strftime("%x"))
# print(n.strftime("%X"))

# new_date = today + dt.timedelta(days=5)

# print(new_date)


# d1 = dt.date(2026, 2, 8)
# d2 = dt.date(2026, 2, 1)

# diff = d1 - d2
# print(diff.days)


# time_now = dt.datetime.now().time()
# print(time_now)


# now = dt.datetime.now()

# print("Hour:", now.hour)
# print("Minute:", now.minute)
# print("Second:", now.second)


date_string = "08/02/2026"
date_obj = dt.datetime.strptime(date_string, "%d/%m/%Y")

print(date_obj.strftime("%d/%m/%y"))
