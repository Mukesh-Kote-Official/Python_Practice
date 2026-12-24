# a = input("Enter First Number:--->").strip()
# b = input("Enter second Number:--->").strip()
# c = input("Enter Third Number:--->").strip()

# # sign hatao aur ek dot hatao, phir check karo ki bacha hua sirf digits hai
# if a.lstrip("+-").replace(".", "", 1).isdigit() and b.lstrip("+-").replace(".", "", 1).isdigit() and c.lstrip("+-").replace(".", "", 1).isdigit():

#     # original input bacha ke rakho (print ke liye)
#     a_show = a
#     b_show = b
#     c_show = c

#     # comparison ke liye number banao
#     a = float(a)
#     b = float(b)
#     c = float(c)

#     if a > b and a > c:
#         print("first number is largest number:--->", a_show)

#     elif b > a and b > c:
#         print("second number is largest number:--->", b_show)

#     elif c > a and c > b:
#         print("Third number is largest number:--->", c_show)

#     elif a == b == c:
#         print("All number are same")

#     elif a == b:
#         print("First and Second are same number")

#     elif a == c:
#         print("First and Third are same number")

#     elif b == c:
#         print("Second and third are same number")

# else:
#     print("Invalid number")


# a = input("Enter First Number:--->").strip()
# b = input("Enter second Number:--->").strip()
# c = input("Enter Third Number:--->").strip()

# if all(x.lstrip("+-").replace(".", "", 1).isdigit() for x in (a, b, c)):
#     x, y, z = float(a), float(b), float(c)

#     if x == y == z:
#         print("Teeno number same hain:--->", a)

#     elif x == y and x > z:
#         print("First aur second number same hain aur sabse bade hain:--->", a)
#     elif x == z and x > y:
#         print("First aur third number same hain aur sabse bade hain:--->", a)
#     elif y == z and y > x:
#         print("Second aur third number same hain aur sabse bade hain:--->", b)

#     else:
#         print("Largest number are:--->", max(a, b, c, key=float))
# else:
#     print("Invalid number")


# a = input("enter the word:--->")


# w = a[::-1]

# if a == w:
#     print("palidrome")

# else:
#     print("not palidrome")


# import random

# a = input("Enter Your number:--->")


# if a.isdigit() and len(a) == 10:

#     print("number Succesfully")
#     print("=" * 60)
#     print("=" * 60)

#     otp = random.randint(1000,9999)

#     print("Your Otp is:--->",otp)

#     o = input("Enter Your number:--->")

#     if o.isdigit and len(o) == 4:

#         if otp == o:

#             print("Otp succesfully verified")

#         else:
#             print("opt is Wrong")

#     else:
#         print("OTP must contain exactly 4 digits.")

# else:
#     print("Mobile Number is not correct!")


# class Mukesh:
#     def __init__(self,name,age,marks):
#         self.name=name
#         self.age=age
#         self.marks=marks

# s = Mukesh("mukesh",20,80)
# print(s.name)
# print(s.age)
# print(s.marks)


# l = [1,0,1,2,3,0]

# b = [i for i in l if i != 0 and i != 1]

# print(b)


# class BankAccount():
#     def __init__(self,name,balence,deposit,withdrawal,current_balence):
#         self.name = name
#         self.balence = balence
#         self.deposit = deposit
#         self.withdrawal = withdrawal
#         self.current_balence = current_balence

# b = BankAccount("Mukesh",10000,5000,2000,13000)
# print(b.name)
# print(b.balence)
# print(b.deposit)
# print(b.withdrawal)
# print(b.current_balence)
















# Feature	                       Kaam
    # Statistics	    :----->     Mean, probability, statistical tests
    # Optimization      :----->	    Best solution find karna
    # Integration       :----->	    Integration calculate karna
    # Linear Algebra    :----->	    Matrix calculations
    # Probability	    :----->     Probability distribution calculate karna
    # Signal Processing :----->     Signals ko analyze karna
# # ======================================================================
# 1. instance variable

#  har object ki apni alag value hoti hai


# class Employees:

#     def __init__(self, name, salary):

#         self.name = name
#         self.salary = salary


# e1 = Employees("mukesh", 20000)
# e2 = Employees("pratik", 30000)
# e3 = Employees("Nikhil", 40000)

# print(e1.name)
# print(e1.salary)
# print(e2.name)
# print(e2.salary)
# print(e3.name)
# print(e3.salary)

# ===============================================================================


# 2. class variable 


# ek common value jo sabhi object use kar sakte hai 

# class student:

#      subject = "Aiml"

#      def __init__(self,name):
#         self.name = name

# e1 = student("mukesh")
# e2 = student("pratik")


# print(e1.name)
# print(e1.subject)
# print(e2.name)
# print(e2.subject)

# ==============================================================

# 4. Instance Method

# object ke data par opration perfome karta hai

# class student:

#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary

#     def display(self):
#         print("name:-->",self.name)
#         print("name:-->",self.salary)

# s = student("mukesh",20000)

# s.display()
        
# =============================================================


# 5. class method 

# class ke data access ya modify karta hai 


# class Employees:  

#     company = "pratik it"

#     @classmethod
#     def change_company(cls,name):
#         cls.company = name
     
# Employees.change_company("Mukesh it")

# print(Employees.company)

# ===================================================



# 6. static method