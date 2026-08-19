class employee:
    language = "Python" # this is a class attribute 
    salary = 12000


bikki = employee()
bikki.language = "Java" # this is instance attribute
print(bikki.language, bikki.salary)

#note: here if we print bikki.language java will print over python bcz instance attributes take preference over class attributes 

