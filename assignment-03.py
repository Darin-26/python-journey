# q1

# user = input('enter a string for palindrome check: ')

# reverse = user[::-1]

# if reverse == user:
#     print('it is a palindrome')
# else:
#     print('it is not a palindrome')

# q2

# nums = [1, 1]
# sum = 0
# size = 0

# for num in nums:
#     sum += num
#     size += 1
    
# avg = sum / size
# print(avg)

# q3

# size1 = int(input('enter size of list 1: '))
# list1 = list()
# for i in range(0, size1, 1):
#     curr = int(input(f"enter element {i} of list1: "))
#     list1.append(curr)
    

# size2 = int(input('enter size of list 2: '))
# list2 = list()
# for i in range(0, size2, 1):
#     curr = int(input(f"enter element {i} of list2: "))
#     list2.append(curr)
    
    
# list1.extend(list2)
# list1.sort()
# print(list1)

# q4

# integers = ( 1, 35, 53381, 492, 351, 572, 46, 29, 47, 45, 92, 85, 565 )
# even = tuple()
# odd = tuple()
# tem_evenlist = list(even)
# tem_oddlist = list(odd)

# for val in integers:
#     if ( val % 2 == 0 ):
#         tem_evenlist.append(val)
#     else:
#         tem_oddlist.append(val)

# print('even tuple is: ', tuple(tem_evenlist))
# print('odd tuple is: ', tuple(tem_oddlist))

# q5

# students = {
#     'darin': 80,
#     'ojas': 89,
#     'parth': 98,
#     'meher': 94,
#     'sai': 81
# }

# print('Menu:\nA. Add a student\nB. Update marks\nC. Search for a student\nD. Display all students and marks')


# menu = input('enter option ( A/ B / C / D): ')

# match(menu):
#     case 'A':
#         print('Add a student')
#         name = input('Enter name of student: ')
#         marks = int(input('Enter marks of student: '))
#         students.update({name: marks})
#         print(f"Added {name} to the dictionary")
        
#     case 'B':
#         print('Update marks')
#         name = input('enter name of student whos marks are to be updates: ')
        
#         if name in students:
#             marks = int(input('enter marks: '))
#             students[name] = marks
#             print(f"updated marks for {name}")
#         else:
#             print(f"error! {name} does not exist in the record")
            
#     case 'C':
#         print('Search for a student')
#         name = input('Enter name of student: ')
        
#         if name in students:
#             print(f"marks for {name} is {students[name]}")
#         else:
#             print(f"error! {name} does not exist in records")
        
#     case 'D':
#         print('Display all students and marks')
#         for name, marks in students.items(): 
#             print(f"Student: {name}, Marks: {marks}")
            
#     case _:
#         print('Please enter a valid option!')



    