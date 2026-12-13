class employee:
    language = "Python" # this is a class attribute 
    salary = 12000

    def getinfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

        @staticmethod #this is a static method which is not dependent on class or instance attributes. So self parameter is not used or needed 
        def greet():
            print("hello nga")


bikki = employee()
bikki.language = "Java" # this is instance attribute
print(bikki.language, bikki.salary)

bikki.greet()
bikki.getinfo()

