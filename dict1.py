# d1 = {"Name":"Raju","Age":25}

# d2 = dict(name="Ram",age=23,city="Ahmedabad",state="Gujarat")

# print(d1)
# print(d2)

# print(d1["Age"])
# # print(d1["city"])
# print(d2.get("name"))
# print(d2.get("city"))
# # print(d2.get())

# del d1["Age"]
# print(d1)

# print(d1.pop("Name"))
# print(d1)

# d2.popitem()
# print(d2)

# d2.clear()
# print(d2)

# d1["Name"] = "Ansh"
# print(d1)

# d1.update({"age":24})
# print(d1)

# d1.update({"age":20})
# print(d1)


d3 = {"Sony Sab":101,"Max":201,"Z Cineme":212,"Star Plus":121,"Disney":555}

for key in d3:
    print(key)

for key in d3.keys():
    print(key)

for value in d3.values():
    print(value)

for k,v in d3.items():
    print(k,":",v)

print(d3.keys())
print(d3.values())
print(d3.items())


# student = {"name": "Raju", "age": 21}
# print(student.get("name"))
# print(student.get("city", "Not Found"))

# student = {"name": "Raju", "age": 21}
# student.update({"age": 22, "city": "Surat"})
# print(student)

# student = {"name": "Raju", "age": 21}
# print(student.pop("age"))
# print(student.pop("city","Not Found"))
# print(student)


student = {"name": "Raju", "age": 21,"Skills":["Maths","Drawing"]}
new_student = student.copy()
print(new_student)
new_student["city"] = "Ahmedabad"
new_student["Skills"].append("Science")
new_student.update({"Skills":["Arts"]})

del new_student["Skills"]
print(student)
print(new_student)


keys = ["math", "science", "english"]
marks = dict.fromkeys(keys, 0)
print(marks)


student = {"name": "Raju","age":25}
print(student.setdefault("age", 20))
print(student)

print(len(student))


l = [1,3,5,6,1,2,9,8,2,3,4,6,7,8,10,5]
f = {}
# {1:2}
count = 1
for i in l:
    if i in f:
        f[i] = count + 1
    else:
        f[i] = count

print(f.items())
