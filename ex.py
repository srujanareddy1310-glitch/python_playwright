#num pattern
    # for n in range(1,5):
    #     for i in range(n):
    #         print(n, end=" ")
    #     print()
# #palindrome 
    # n = input("Enter a number: ")
    # rev = n[::-1]
    # if n == rev:
    #     print(f"{n} is a palindrome")
    # else:
    #     print(f"{n} is not a palindrome")
# #using fun
    # def palindrome(str):
    #     if str == str[::-1]:
    #         print(f"{str} is a palindrome")
    #     else:
    #         print(f"{str} is not a palindrome")

    # text = input("Enter a string:")
    # palindrome(text)

#reversing a num without strings
# n = int(input("enter a number:"))
# sol = 0
# while n>0:
#     r = n%10
#     sol = sol*10+r
#     n = int(n/10)
# print(sol)    

#sqrt 
# n = int(input("number:"))
# for i in range(1,n):    
#     if  n == i*i:
#         print(i)
str = "happy feast"
vow = "aeiou"
count=0
for char in str.lower():
    if char in vow:
        count+=1
print(count)
str = "mini mano"

        
    


    
  

   





  
   
    
