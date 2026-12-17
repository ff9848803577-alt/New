 # Inheritance is a way of creating a new class from an existing class
'''class Employee:  # this is base class
       #code

   class Programmer(Employee):  #Inheritated class
         #code

 1. Here we can use the method and attibutes of 'Employee' in 'Programmer' object.
 2. Also we can overwrite and add new attributes and methods in 'Programmer' class.
'''


class Employee:
    company = 'IOE'
    def show(self):
        print(f"The name of the Employee is {self.name} and the salary is {self.salary}")


class Programmer(Employee):
    company = "IOE Infotech"
    def showLanguage(self):
        print(f"The name is {self.name} and he is good with {self.language}")


a = Employee()
b = Programmer() 

print(a.company, b.company)

# This is one child inherits from one parent