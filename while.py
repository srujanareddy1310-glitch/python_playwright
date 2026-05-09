# a=1
# while a<=10:
#     print(a, end=" ")
#     a+=1

# print 1 to 10

# b = -25
# while b<= -5:
#     print(b, end=" ")
#     b+=1

#first n natural num
a = int(input("Enter a number: "))
i = 1
while i<=a:
  print(i)
  i +=1
  
#sum of n natural numbers from 1
n = int(input("Enter a number: "))
s= 0
while n>0:
 s=s+n
 n=n-1
print(s)

#multiplication of a gvn number
num = int(input("Enter a number: "))
i = 1
while i<11:
    n = 0
    n = num*i
    print(f"{num}*{i}={n}")
    i+=1

#display numbers in a string
str = input("Enter a word:")
i = 0
count = 0
while i<len(str):
    count+= 1
    i += 1
print(count)
# no.of digits in a number
d= int(input("Enter a number: "))
count = 1
while d>=10:
    d = d//10
    count+=1
print(count)