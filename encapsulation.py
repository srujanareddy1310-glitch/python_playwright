class Car:
    def __init__(self,brand,speed):
        self.__brand = brand 
        self.__speed = speed
    def accelerate(self,increment):
        if increment > 0:
            self.__speed += increment
    def brake(self,decrement):
        if decrement > 0 and self.__speed and self.__speed - decrement >=0:
            self.__speed -= decrement
    def get_speed(self):
        return self.__speed
    def get_brand(self):
        return self.__brand
    def display_info(self):
        print(f"brand: {self.__brand} | speed: {self.__speed}km/h")
my_car = Car("Honda", 80)
my_car.accelerate(20)
my_car.display_info()