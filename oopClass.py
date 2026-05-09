class Car:
    wheels = 4 
    #constructor 
    def __init__(self,brand,model):    
     self.brand = "Tata" #instance attributes
     self.model = "S2"   #instance attributes
     
    def display_info(self):
     print(f"{self.brand} {self.model} has {self.wheels} wheels")
#creating an object
my_car = Car("Toyota","Corolla")
my_car.display_info()

#Accessing attributes
print(my_car.brand) 
print(Car.wheels)

