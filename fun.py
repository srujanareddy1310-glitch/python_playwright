# sort tuples using Lambda.
t1 = (0,9,4,2,5)
t2 = list(t1)
print(t2)
t3 = sorted(t2,key=lambda a:a)
print(t3)
t4 = tuple(t3)
print(t4)
# Write a Python program to square and cube every number in a given list of integers using Lambda
l1 = [2,4,9,8]
sq = list(map(lambda x:x**2,l1))
cub = list(map(lambda x:x**3,l1))
print(sq)
print(cub)
# Write a Python program to count the even and odd numbers in a given array of integers using Lambda.
num = [2,3,7,6]
even_num = list(filter(lambda x:x%2==0,num))
odd_num = list(filter(lambda x:x%2!=0,num))
print(len(even_num))
print(len(odd_num))
#Write a Python program to add two given lists using map and lambda
add_lambda = list(map( lambda x,y: x+y, l1,num ))
print(add_lambda)