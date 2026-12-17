class Employee:
    company = "ITC"
    salary = 100000  

    def show(self):
        print(f"The name of the Employee is {self.company} and the salary is {self.salary}")

class Coder:
    language = "Python"

    def printLanguages(self):
        print(f"Out of all the languages here is your language: {self.language}")

class Programmer(Employee, Coder):
    company = "ITC Infotech"

    def showLanguage(self):
        print(f"The name is {self.company} and he is good with {self.language} language")

a = Employee()
b = Programmer()

b.show()
b.printLanguages()   
b.showLanguage()

# ONe child inherits from tow or more parents