from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def speak(self):
        print("Bow")
class Dog(Animal):
    def speak(self):
        print("Woof")
dog = Dog()
dog.speak()