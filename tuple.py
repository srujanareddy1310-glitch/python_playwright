my_tuple=(1,2,3,4,5)
print(my_tuple[2])
print(len(my_tuple))

tup =(1,2,3,9)
tup2= tup*2
print(tup2)
print(tup2[:2])
#tuple_reverse
print(my_tuple[::-1])
#access nested tiples
tuple1 = ("orange",[10,20,30],(5,15,25))
print(tuple1[2][1])
#tuple with single item
t = (50)
print(t)
#unpack the tuple into 4 variables
tup2 = (1,2,4,"hello")
a,b,c,d = tup2
print(a)
print(b)
print(c)
print(d)

#swap 2 tuples
a = (2,3,5,True)
b = (2,5,7,False)
a,b = b,a
print(a)
print(b)
#copy specific elements from tuple
a = tup[2]
print(a)
#list to tuple
l = [1,2,9,"hello"]
t1 = tuple(l)
print(t1)