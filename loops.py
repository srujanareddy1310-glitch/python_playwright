# for i in range (1,26):
#   print(i, end=' ')

# for i in range(-25,-4):
#   print(i, end=' ')

# for i in range(1,11):   #print 1 to 10 natural numbers
#   print(i, end=' ')

# n = int(input("Number: "))  #sum off n natural numbers
# sum = 0
# for i in range(1, n + 1):
#     sum+=i
# print(sum)

# #Table
# num = int(input("Enter a number: "))  
# for i in range(1,11):
#     mul=0
#     mul = num*i
#     print(f"{num} * {i} = {mul}")

# #display numbers from a string

# s = input("Enter a string: ")
# for i in range(len(s)):
#     if(s[i].isdigit()):
#         print(s[i], end= " ")
# s2 = len(s)
# print(s2)
#count the number of digits in a number
n = int(input("Number:"))
count=0
for i in str(n):
    n=n//10
    count+=1
    
print(count)
# s = len(str(n))
# print(s)

  




   



