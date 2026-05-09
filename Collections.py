#List - 
l = [9,2.9,"Help",True,7]
print(l[2])
print(len(l))
if len(l) ==0:
    print("list is empty")
else:
    print("list is not empty")
#list manipulation
l[3] = 200
print(l)
#appending a num
l.append(600)
print(l)
#insert a num
l.insert(2,300)
print(l)
#reomving a num
l.remove(600)
print(l)
#remove a num with index
del l[0] 
l.pop(1) #pop method 
print(l)
#sum n average
l1 = [1,4.9,96,10]
print(sum(l1))
l2 = len(l1)
avg = sum(l1)/l2
print(avg)
#reverse a list
l1.reverse()
print(l1)
#squares
l3 =[2,3,5,6,7]
m = []
for i in l3:
    m.append(i*i)
print(m)

#sq = [x**2 for x in range(5)] #[0,1,2,3,4]

#count occurances
n = [2,2,8.5, 3,10,10,10]
n2= n.count(10)
print(n2)

#max n min
print(min(l3))
print(max(l3))

#create a copy of a list
l5 = l3
print(l5)
#sort a list of elements
m1 = [9,30,2,1]
m1.sort()
print(m1)
#combine 2 lists
print(l3 + m1)


