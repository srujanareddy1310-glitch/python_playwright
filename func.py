def greet(name):
    return " Hello, " + name
print(greet("Alice")) 

#Define a funtion to calculate the sum, difference , multiples and division of 2 numbers

def add(a,b):
   print(a+b)
   print(a-b)
   print(a-b)
   print(a/b)
add(2,9)
#Write a Python function to find the maximum of three numbers.
def max(a,b,c):
    if(a>b) and (a>c):
        print(a)
    elif(b>a) and (b>c):
        print(b)
    else:
        print(c)
max(20,40,10)
 #fun to sum all the numbers in a list
def sum(num):
   total =0 
   for i in num:
         total += i
         print(total)
l1 = [2,9,5,3]
print(sum(l1))
#factorial of non neg number 
def fact(num):
    res = 1
    for i in range(1,num+1):
        res = res*i
    print(res)
fact(6)
#print even num from a list 
def even(n):
    if n%2==0:
        print("even")
    else:
        print("odd")
even(11)


       
   




    
    