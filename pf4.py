# class Student:
#     def __init__(self, name, cgpa):
#         self.name = name
#         self.cgpa = cgpa
    
#     def get_cgpa(self):
#         return self.cgpa
    
    
# stu1 = Student("darin", 8.2)
# stu2 = Student("tanu", 8.4)

# print(stu2.get_cgpa())

# class Student:
#     college_name = "ABC"
    
#     def __init__(self, name, gpa):
#         self.name = name
#         self.gpa = gpa
        
# stu1 = Student("Rahul", 9.2)

# print(stu1.college_name)
# print(Student.college_name)

# class Laptop:
#     storage_type = 'ssd'
    
#     def __init__(self, ram, storage):
#         self.ram = ram
#         self.storage = storage

#     @classmethod
#     def get_storage_type(cls):
#         print(f"storage type = {cls.storage_type}")
    
#     def get_info(self):
#         print(f"laptop has {self.ram} ram and {self.storage} {self.storage_type}")
         
#     @staticmethod
#     def calc_discount(price, discount):
#         final_price = price - ( discount * price / 100 )
#         print(f"discounted ptice = {final_price}") 
        
# l1 = Laptop('16gb', '512gb')
# l2 = Laptop('8gb', '256gb')

# Laptop.get_storage_type()

# l1.calc_discount(40000, 10)

# class Product:
#     count = 0
    
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#         Product.count += 1
    
#     def get_info(self):
#         print(f"Price of {self.name} is Rs.{self.price}")
    
#     @classmethod
#     def get_count(cls):
#         print(f"total objects stored is {cls.count}")
        
#     @staticmethod
#     def discount(price, percentage):
#         final = price - (( price * percentage) / 100)
#         print(f"final price is {final}")

    
# p1 = Product("phone", 20000)
# p2 = Product("laptop", 50000)
# p3 = Product("pen", 10)

# p1.discount(p1.price, 5)

# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self.__balance = balance
        
#     def get_balance(self):
#         return self.__balance
        
# acc1 = BankAccount("darin", 10000)
        
# print(acc1.name, acc1.get_balance()) 


# class Student:
#     def __init__(self, name, cgpa):
#         self.name = name
#         self.cgpa = cgpa
        
#     def get_cgpa(self):
#         return self.cgpa
        
# stu1 = Student("Darin", 8.2)

# print(stu1.cgpa) 

# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self.__balance = balance
        
#     def get_balance(self):
#         return self.__balance
        
# acc1 = BankAccount("Darin", 10000)

# print(acc1.get_balance())

# class Employee:
#     start_time = "10am"
#     end_time = "6pm"
    
# class Teacher(Employee):
#     def __init__(self, subject):
#         self.subject = subject
     
# t1 = Teacher("math")
   
# print(t1.subject, t1.start_time, t1.end_time)


        
 
 