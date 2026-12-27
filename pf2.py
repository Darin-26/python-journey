# age = int(input('enter age: '))

# if age >= 18:
#     print('u can vote')
# else:
#     print('u cannot vote')

# color = '32';

# if color == 'red':
#     print('stop')
# elif color == 'green':
#     print('go')
# elif color == 'yellow':
#     print('lookout')
# else:
#     print('enter valid color')

# username = input('enter username: ')
# password = input('enter password: ')
# inp = input('enter password now for login: ')

# if inp == password:
#     print('logged in')
# else: 
#     print('wrong password')

# num = int(input('Enter your number: '))

# if num % 2 == 0:
#     print('even')
# else:
#     print('odd')

# username = input('enter username: ')
# password = input('enter password: ')

# if (username == 'admin' and password == 'pass'):
#     print('success')
# else:
#     if (username != 'admin'):
#         print('wrong username')
#     else:
#         print('wrong password')

# color = input('enter color: ')

# match color:
#     case 'green':
#         print('go')
#     case 'red':
#         print('stop')
#     case 'yellow':
#         print('lookout')
#     case _:
#         print('invalid color')

# count = 1;

# while count <= 5:
#     print('hello world')
#     count += 1
    
# count = 1;

# choice = int(input('enter num whos table u want: '))

# while count <= 10:
#     print(choice, ' * ', count , ' = ', choice * count)
#     count = count + 1

# i = 1;

# while (i<= 10):
#     if (i%6 == 0):
#         i = i + 1
#         continue
#     print(i)
#     i = i + 1

# print('outside loop now')

# i = 1

# while (i <= 10):
#     if (i % 2 == 0):
#         i = i + 1
#         continue
#     print(i)
#     i = i + 1

# string = 'darino'

# if 'o' in string:
#     print('o exists in string')
    
# for i in range(5):
#     print(i+1)
    
# for char in string:
#     print(char)
    
# ans = 0 

# for ch in string:
#     if(ch == 'i'):
#         ans = ans + 1

# print(ans)

# word = 'artificial'
# count = 0

# for ch in word:
#     if(ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u'):
#         count += 1
        
# print(count)

# for i in range(0, 10, 2):
#     print(i)

# choice = int(input('enter value of n: '))
# ans = 0

# for i in range(0, choice + 1, 1 ):
#     ans = ans + i;

# print('sum of ', choice, ' natural numbers is ', ans)

# def hello(name):
#     print('hello', name)
    
# hello('darin')

# def sum(a,b):
#     s = a + b
#     return s

# print(sum(2,3))

# def avg(a, b, c):
#     s = a + b + c
#     average = s / 3
#     return average

# print(avg(10,30,50))

# def sum (a, b = 1):
#     return a + b

# print(sum(4))

# sum = lambda a, b: a + b
# print(sum(4,5))



def fact(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
        
    return fact

n = int(input('enter n: '))
print(fact(n))