# for i in range(1,5):    
#     if i <= 5:
#         n = "*"
#         n = n*i
#         print(n)

# # triangle
# rows = 4
# for i in range(1, rows+1): 
#     for j in range(rows - i):
#         print(" ", end=" ")
#     for k in range(2*i-1):
#         print('*', end=" ")
#     print()        

#avg
# num1 = int(input("a:"))
# num2 = int(input("b:"))
# sum = num1+num2
# avg = sum/2
# print(avg)

#cummulative sum 
# previous_num = 0
# for i in range(10): 
#     c_sum= previous_num + i
#     print(f"sum of cummulative num {c_sum}")
#     previous_num = i
# even indexing
# S = "Healthy"
# even_s = S[0::2]
# print(even_s)

#fibonacci series
# n = int(input("Enter a number:"))
# a = 0
# b = 1
# sum = 0
# count = 0
# while(sum<=n):
#     print(sum, end="")
#     count = count+1
#     a = b
#     b = sum
#     sum = a + b
#     print(end =" ")
# s1 = "Minimanio"
# evn_c = " "
# for i in range(len(s1)):
#     if i%2 ==0:
#         evn_c += s1[i]
# print(evn_c)
# n1 = 2
# n2 = 3
# print(f"Before swap {n1},{n2}")
# n1,n2 = n2,n1
# print(f"After swap {n1},{n2}")
    
# factorial with a loop
# num = int(input("Enter a number:"))
# fact = 1
# for i in range(1,num+1):
#     fact = i * fact
# print(fact)
#remove duplicates from a list
# l1 = [2,8,4,6,8,2,6,1,5]
# S1 = list(set(l1))
# print(S1)

# List Comparison and Boolean Logic
# l = [1,2,3,1]
# if l[0]==l[-1]:
#     print(True) 
# else:
#     print(False)

# print numbers which are divisible by 5
# l1 = [10,9,30,25,8]
# for i in l1:
#     if i%5==0:
#         print(i)

#
# fruits = ["apple", "banana", "cherry", "date", "elderberry"]
# fruits.append("fig")
# fruits.remove(fruits[1])
# print(fruits)

# String reverse
# text = "Life"
# rev = text[::-1]
# print(rev)

#vowel frequency
# vow = "aeiou"
# count = 0
# text1= "Stable life is hard to achieve"
# for char in text1.lower():
#     if char in vow:
#       count+= 1
# print(count)

#removing duplicates
# l1 = [2,4,5,2,4,8,9]
# l = set(l1)
# print(l) #set always holds unique values
# print(list(l)) 

#list comparision n boolean logic
# l = [20,10,60,40,20]
# if l[0] == l[-1]:
#    print(True)
# else:
#    print(False)

# By using def function 
def list(l):
    if l[0] == l[-1]:
        print(True)
    else:
        print(False)

list1 = [20,30,90,60,20]
list(list1)


   










        