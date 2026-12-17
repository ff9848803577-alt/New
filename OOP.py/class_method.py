class Employee:
    a = 1
    def show(self):
        print(f"The class value of a is {self.a}")

e = Employee()
e.a = 45

e.show() # here it will print 45 bcz self always prints instance attributes

#show if we want to print the class value of a which is 1 in that case @classmethod is used 
 
class Employee:
    a = 1
    @classmethod # is a type of decorator 
    def show(cls):
        print(f"The class value of a is {cls.a}")

e = Employee()
e.a = 45

e.show()
    
