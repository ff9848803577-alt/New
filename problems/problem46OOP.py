'''Create a class with a class attribute a; create an object from it and set 'a' 
directly using object a = o. Does this change the class attribute?'''

class Demo:
    a = 3 

o = Demo()
print(o.a) # prints the class attribute bcz instance attibute is not present

o.a = 0 # instance attibute is set 
print(o.a) # prints the instance attibute bcz instance attibuetis present

print(Demo.a) # prints the class attribute bcz instance attibute is not present in class
