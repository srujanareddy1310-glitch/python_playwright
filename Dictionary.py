# Exercise 1: Perform basic dictionary operations
thisdict = {"name": "srujana", "age": "24", "city": "Hyderabad"}
thisdict["profession"] = "Doctor"
print(thisdict)
thisdict["age"] = 40
print(thisdict)
print(thisdict["city"])
# Exercise 2: Perform dictionary operations
del thisdict["profession"]
print(thisdict)
a = "name" in thisdict
print(a)
b = "colour" in thisdict
print(b)
# Exercise 3: Dictionary from Lists
Keys = ["Ten", "twenty", "Thirty"]
Values = [10, 20, 30]
c_dict = dict(zip(Keys, Values))
print(c_dict)

# Exercise 4: Clear Dictionary
thisdict.clear()
print(thisdict)
# Exercise 5: Merge two Python dictionaries into one
d1 = {"name": "hello", "age": 5}
d2 = {"city": "hyd"}
d3 = {**d1,**d2}
print(d3)

# Exercise 7: Access Nested Dictionary

sampleDict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}
print(sampleDict["class"]["student"])

# Exercise 8: Print the value of key ‘history’ from nested dict
print(sampleDict["class"]["student"]["marks"]["history"])
# Exercise 9: Modify Nested Dictionary
sampleDict["class"]["student"]["marks"]["history"] = 95
print(sampleDict)
# Exercise 10: Initialize dictionary with default values
employees = ['Kelly', 'Emma']
defaults = {"designation": 'Developer', "salary": 8000}
c = dict.fromkeys(employees, defaults) 
print(c)