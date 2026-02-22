# Simple Class

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def printall(self):
        print(f"My name {self.name} and age is {self.age}")
    
my_name = Person("Mohamed","35")
my_name.printall()