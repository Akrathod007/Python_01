# Group Employees by Department :

dept = {}
employees = [
    ("Ansh", "IT"),
    ("Raju", "HR"),
    ("Kaju", "IT"),
    ("Maju", "Finance"),
    ("Happy", "Finance")
]

for name,d in employees:
    if d not in dept:
        dept[d] = set()
    dept[d].add(name)

print(dept)


'''
    d = {k:v}
    d[K2] = v2
'''


# Find All Unique Characters Across Multiple Strings


# strings = ["python", "java", "c++", "sql"]

# unique = set()

# for i in strings:
#     for ch in i:
#         unique.add(ch)
# print(unique)


# Map Students → Multiple Marks, Calculate Total :

# marks = {
#     "Ansh": [90, 85, 88],
#     "Riya": [92, 81, 79],
#     "Kunal": [75, 80, 70]
# }

# total ={}

# for student in marks:
#     sum = 0
#     for m in marks[student]:
#         sum = sum + m
#     total[student] = sum

# print(total)

'''
    Check if All Characters Unique

    text = "hello"

    
    Check Anagrams Using Dictionary and Set

    word1 = "listen"
    word2 = "silent"
'''

# word1 = "listen"
# word2 = "silent"

# freq1 = {}
# freq2 = {}
'''
    a : 1
    a
'''

# for ch in word1:
#     freq1[ch] = freq1.get(ch,0) + 1

# for ch in word2:
#     freq2[ch] = freq2.get(ch,0) + 1

# print("Freq 1 :",freq1)
# print("Freq 2 :",freq2)

# if freq1 == freq2:
#     print("Anagram")
# else:
#     print("Not Anagram")


'''
Build Index of Words :

text = "python is fun python is fast"

 t = {"python" : {0,3}}
'''

text = "python is fun python is fast"
words = text.split()
print(words)

index = {}

for pos in range(len(words)):
    word = words[pos]
    if word not in index:
        index[word] = set()
    index[word].add(pos)

print(index)


'''
word = "Banana"



Detect If Any Two Words Share Same Characters :

words = ["cat", "dog", "tiger", "got"]

set = []

set = [{"C","a","t"},{}]

for i in range(len(set)):
    for j in range(i+1,len(set)):
        if set[i].intersection(set[j]):
            print(words[i] and words[j] share same characters)

            

Find Students Appearing in At Least 2 Subjects :

subjects = {
    "math": {"Ram", "Piya", "Kunal"},
    "science": {"Piya", "Mihir", "Ram"},
    "english": {"Ram", "Kunal"}
}


count = {
    "Stduent" : 2
}

for i in count:
    if count[i] >= 2:
        


    
Find Highest Marks From Dictionary :
marks = {"Ansh": 90, "Riya": 95, "Kunal": 88}



Swap Keys and Values :
d = {"a": 1, "b": 2}

swap = {}
for k,v in d:
    swap[v] = k

Generate Dictionary of Numbers and Their Squares

25
1-> 25

1:1
2:4
3:9



data = [("ram",30),("shyam",20)]

print(f"name is {name} ang age is {age}")


Task 1:
w1 = "apple"
w2 = "grapes"


Task 2:
s = "hello world"

Remove Vowels from string


Task 3:
s = "Hello@123#"

    
'''

t = [(1,2,3),(4,5,6)]

temp = []

for a,b,c in t:
    temp.append(a+b)

print(temp)


