#define a class - name, age and gender and call it 

class person:
    name = "Srujana"
    def __init__(self,age,gender):
      self.age = age
      self.gender = gender
    def display_info(self):
      print(f"{self.name} is {self.age} year old and she is {self.gender} ")
my_name = person(24,"Female")     
my_name.display_info()

