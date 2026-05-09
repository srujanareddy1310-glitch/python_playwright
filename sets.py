#basic operations
fruits = {"apple","banana","mango", "orange"}
fruits.add("grape")
print(fruits)
fruits.remove("banana")
print(fruits)
fruits.discard("mango")
print(fruits)
#union of sets
s1 = {1,3,9,7}
s2 = {7,9,5,0}
s3 = s1|s2
print(s3)
#intersection of sets 
set1 = {2,9,0}
set2 = {3,9,5}
s = set1 & set2
print(s)
#difference of sets
s3 = set1 - set2
print(s3)
#symmetric difference
s4 = {2,8,5,1}
s5 = {1,4,5,6}
s4.symmetric_difference(s5)
print(s4)
#add a list of elements to set 
#boolean values are not printed 
set4 = {"happy", 1, 3, 8, True}
l1 = [2,"hello"]
set4.update(l1)
print(set4)
#set difference update 
set5 = {1, 4, 5, 9}
set6 = {4,10,1,8}
set5.difference_update(set6)
print(set5)
#remove items from set simultaneously
s7 = {3,4,"dog",2}
s7.difference_update({"dog",2})
print(s7)
#check subset
set8 = {8,7,"cat", 3, 9,1,0,4}
set9 = {8,7,3,"rat"}
s6 = set9.issubset(set8)
print(s6)
#superset
s7 = set8.issuperset(set9)
print(s7)
