# One parent, multiple children

class Employee:
    def __init__(self, name):
        self.name = name

    def work(self):
        print(f"{self.name} is working")

class Developer(Employee):
    def code(self):
        print(f"{self.name} is working code")

class Designer(Employee):
    def design(self):
        print(f"{self.name} is creating designs")


d1 = Developer("Boka")
d2 = Designer("Babez")

d1.work()
d1.code()
d2.work()
d2.design()

# Both children share work() from Employee, but each has its own methods. Developer can't call design(), and Designer can't call code().