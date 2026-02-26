s1 = 'Ram'
s2 = "Shyam \n Kumar"
s3 = '''Doremon    
'''

# print(s1,s2,s3)
# print(s1[0])
# print(s1[-1])

s4 = "Shinchan kumar"

print(s4[:6])
print(s4[0:])
print(s4[::4])
print(s4[0:7:3])

print(s4[::-1])

print(s4[-5:-2])
# print(s4[-2:-5])

print("Upper: ",s4.upper())
print("Lower: ",s4.lower())
print("Title: ",s4.title())
print("capitalize: ",s4.capitalize())
print("swap case : ",s4.swapcase())

print("find :",s4.find("kumar"))
print("find : ",s4.find("h"))
print("rfind :",s4.rfind("h"))
print("find : ",s4.find("y"))

print("Index :",s4.index("h"))
# print("Index :",s4.index("y"))
print("rindex : ",s4.rindex("h"))

print("count : ",s4.count("Sh"))

print("Start with :",s4.startswith("S"))
print("Start with :",s4.startswith("s"))

print("Ends with : ",s4.endswith("r"))
print("Ends with : ",s4.endswith("kumar"))

s5 = "   ben10   "
print(s5.strip())

print("  Motu  ".strip())
print("  Motu  ".lstrip())
print("  Motu  ".rstrip())

s6 = "Motu"

print(s6.replace("Motu","Patlu"))

s7 = "Hello"
print(s7.replace("ll","krisha"))

s8 = "a b c"
s9 = s8.split()
print(s9)
print(type(s9))

s10 = "Ram-Kumar"
print(s10.split("a"))

s11 = "krisha@gmail.com"
print(s11.split("@"))

s12 = 'a-b-c-d-e-f'
print(s12.rsplit("-",2))

s13 = "a\nb\nc"
print(s13.splitlines())

print("Ram".join(["a","b","c"]))


s14 = "Nobita"
s15 = "123"
s16= "  "

print(s14.isalpha())
print(s14.isalnum())
print(s14.isdigit())
print(s15.isdecimal())
print("⅔".isnumeric())

print("s18".isidentifier())
print("18s".isidentifier())
print(s16.isspace())

print(s14.islower())
print(s14.isupper())
print(s14.istitle())


s17 = "Namaste Duniya"

print(s17.center(22,'$'))

s18 = "Gian"
print(s18.ljust(10,'@'))
print(s18.rjust(10,"`"))

print("42".zfill(10))

print("my name is {}".format("Ansh")+" age is {}".format(20))
print("my name is {} and age is {} ".format("Ansh",20))

print("Name :{name}".format_map({"name":"Ram"}))

print("length : ",len(s17))

name = "Dhaval"
age = 1

print(f"Name is {name} and age is {age}")

print("My name is {} and I am {} years old.".format(name, age))

print("My name is %s and I am %d years old." % (name, age))

s = "1.5"
# print(int(s))
print(float(s))


print('Hello "world"')

print("\112\134\144")

print("\x42")