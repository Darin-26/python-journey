# q1

# salary = int(input('enter salary: '))
# if salary < 30000:
#     tax = 0.05
#     net = salary + (salary * tax)
# elif ( salary > 30000 and salary < 70000 ):
#     tax = 0.15
#     net = salary + (salary * tax)
# else:
#     tax = 0.25
#     net = salary + (salary * tax )

# print(net)


# q2

# def even(a, b):
#     for i in range(a, b + 1, 1):
#         if ( i % 2 == 0):
#             print(i)
            
# even(2, 10)


# q3

# def digits(a):
#     while a != 0:
#         digit = a % 10
#         print(digit)
#         a = a // 10
    
# digits(123)


# q4

# def count(number):
#     ans = 0
#     while number > 0:
#         ans += 1
#         number = number // 10
#     print(ans)
        
# count(123)
        
        
# q5

# def sum(number):
#     ans = 0
#     while number > 0:
#         digit = number % 10
#         ans = ans + digit
#         number = number // 10
#     print(ans)

# sum(123)        


# q6

# for i in range(1, 101, 1):
#     if (i %  3 == 0 ) and ( i % 5 == 0 ):
#         print(i)
        
        
# q7

# while True:
#     choice = input('enter n: ')
    
#     if choice == 'Quit':
#         break
    
#     n = int(choice)
    
#     if n > 0:
#         print('positive')
#     else:
#         print('negative')


# q8

# def calculator(num1, num2, operation):
#     if operation == '+':
#         print(num1 + num2)
#     elif operation == '-':
#         print(num1 = num2)
#     elif operation == '*':
#         print(num1 * num2)
#     elif operation == '/':
#         print(num1 / num2)

# num1 = int(input('enter num1: '))
# num2 = int(input('enter num2: '))
# operation = input('enter operation(+, -, *, /): ')

# calculator(num1, num2, operation)


# q9

# def is_prime(number):
#     if number == 1:
#         print('1 is neither prime nor composite. enter a number greater than 1')
    
#     for i in range(2, number, 1):
#         if number % i == 0:
#             print(f"{number} is not prime")
#             break
#         else:
#             print(f"{number} is a prime number")
#             break
        
# num = int(input('enter number to check for prime or not prime: '))
# is_prime(num)


# q10

secret = 74

while True:
    user = int(input('guess the number: '))
    if user > secret:
        print('too high! go lower')
    elif user < secret:
        print('too low! go higher')
    else:
        print('correct guess! good job!')
        break
        
