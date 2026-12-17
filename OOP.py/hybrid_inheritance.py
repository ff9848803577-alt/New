class Employee:
    def show(self):
        print("Employee")

class Developer(Employee):
    def show(self):
        print("Developer")

class Tester(Employee):
    def show(self):
        print("Tester")

class FullStack(Developer, Tester):  # hierarchical + multiple = hybrid
    pass

f = FullStack()
f.show()
print(FullStack.mro())

'''
Tips:

1. Use super() instead of hard-coding the parent name, especially with multiple inheritance.
2. ClassName.mro() shows the lookup order, which helps when debugging unexpected method calls.
3. Use isinstance(obj, Class) and issubclass(Child, Parent) to check inheritance relationships.
'''