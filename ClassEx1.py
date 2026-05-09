# create a class name, des, salary, company name 
#des and salary by creating the object 

class org:
    name = "Srujana"
    company = "Cognizant technology solutions"
    def __init__(self,des,salary):
        self.des = des          
        self.salary = salary
    def display_info(self):
        print(f"I am {self.name} working as an {self.des} in {self.company} with {self.salary} lpa ")
my_details = org("Associate", 5.7)
my_details.display_info()
