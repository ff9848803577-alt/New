# object oriented programming is a approach of solving a problem by creating an object.
# this principel focuses on using reuseable codes
# class is a blue print type which is blank and once it is filled object is formed 

class employee:
    language = "Py" # this is a class attribute 
    salary = 12000


bikki = employee()
bikki.name = "bikki" # this is instance attribute
print(bikki.name, bikki.langauge, bikki.salary)


rohan = employee()
rohan.name = "rohan roro" # this is instance attribute
print(rohan.name, rohan.langauge, rohan.salary)

#here name is instance attribute and salary and language are class atributes as they directly belong to class


