# OOP advanced topics
# inharetance
# polymorphism
# encapsulation
# abstraction

class Vehicle:
    def __init__(self, brand, model, vin):
        self.brand = brand
        self.model = model
        self.__vin = vin  #private attribute
        
    # use a get method for private attribute access outside class
    def get_vin(self):
        return self.__vin
    
    # move method for vehicle
    def move(self):
        print(f"{self.brand} {self.model} is moving")

class Car(Vehicle): # inharetance everything from vehicle + add color
    def __init__(self, brand, model, vin, color):
        super().__init__(brand, model, vin)
        self.color = color
        
    def move(self):
        print(f"{self.brand} {self.model} is driving, moving on ther land")

class Boat(Vehicle): # inharetance everything from vehicle
    def move(self):
        print(f"{self.brand} {self.model} is sailing, moving on the water")
        
# create instances to show polymorphism in action

my_car = Car("Skoda", "Octavia", "12345", "Red")
my_boat = Boat("Yamaha", "WaveRunner", "67890")

my_fleet_vehicales = [my_car, my_boat] #list of objects
toggle = True

# loop throught all vehicales to move together
if toggle:
    for vehicle in my_fleet_vehicales:
        vehicle.move() # different behaviors for different types of vehicles

# Due encapsulation we cannot access vin diractly but we can can access brand, model, color
print(my_car.brand)
print(my_car.model)
print(my_car.color)
# print(my_car.vin)
# print(my_car.__vin) # AttributeError: 'Car' object has no attribute '__vin'
print(my_car.get_vin())    # here we can access private attribute in class
    


