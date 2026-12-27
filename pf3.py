# word1 = 'hello'
# word2 = 'world'

# print(word1 + " " + word2)

# print(word1[1])

# print(word2[0:])

# a = 5
# b = 10
# sum = a + b

# print('sum of {0} and {1} is {2}'.format(a, b, sum))

# print('values of vars {a} and {b}'.format(a=5, b=10))

# a = 5
# b = 10

# print(f'sum of {a} and {b} is {a+b}')


# nums = [1,2,3]
# marks = [99, 89, 100, 65, 92]
# marks[2] = 74
# print(marks[0:3])

# nums.append(4)
# nums.insert(1, 20)
# nums.sort()
# nums.reverse()

# print(nums)

# numbers = [1, 3, 5, 6, 42]
# key = 6
# idx = 0

# for num in numbers:
#     if (num == key):
#         print(f'{key}found at index {idx}')
#         break
#     idx += 1
        
        
# tup = (1,2,3,4,5)

# print(tup[:])

# for val in tup:
#     print(val)

# print(tup.index(4))
# print(tup.count(20))

# dict = {
#     'name': 'darin',
#     'cgpa': '8.1',
#     'subjects': ['math', 'science']
# }

# dict_keys = dict.keys()
# dict_values = dict.values()
# dict_items = dict.items()

# print(dict_items)
# print(dict_values)
# print(dict_keys)


# print(dict.get('cgpa'))

# set = { 2, 3, 4, 5, 6, 6}

# set.add(50)
# set.remove(2)
# set.pop()
# set.clear()

# s1 = { 1, 2, 3, 4, 5}
# s2 = {4 ,5 , 8, 9, 10}

# print(s1.union(s2))
# print(set)

# info = [
#     ('alice', 'math'),
#     ('bob', 'science' ),
#     ('alice', 'science'),
#     ('charlie', 'math'),
#     ('bob', 'math'),
#     ('alice', 'english'),
#     ('charlie', 'english')
# ]

# courses = set()


# for name,course in info:
#     if course == 'English':
#         print(name)
    

# print(name)

# linear search in list

# target = 20
# nums = [10,20,30,40,50,70]
# index = 0

# for i in nums:
#     if i == target:
#         print(index)
#         break
#     index += 1
    

info = [
    ('alice', 'math'),
    ('bob', 'science' ),
    ('alice', 'science'),
    ('charlie', 'math'),
    ('bob', 'math'),
    ('alice', 'english'),
    ('charlie', 'english')
]

# courses = set()
# english = set()

# for tup in info:
#     courses.add(tup[1])
#     if (tup[1] == 'english'):
#         english.add(tup[0])

# print(courses)
# print(english)

dict = {}

for name, course in info:
    if(dict.get(name) == None):
        dict.update({name: set()})
        dict[name].add(course)
    else:
        dict[name].add(course)
        
print(dict)



