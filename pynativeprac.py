numbers = [10, 20, 30, 40]
del numbers[1]
numbers.remove(40)
print(numbers)

aList = [10, 20, 30, 40, 50, 60, 70, 80]
print(aList[:4])
print(aList[3:])

data = [10, 5, 8, 20]
data.sort(reverse=True)
print(data[0])

nums = [1, 2, 3, 2, 1]
print(nums.count(2))
print(nums.index(1))

if 2 in nums:
    print("hey")

aList = [5, 10, 15, 25]
print(aList[::-2])

sampleList = [10, 20, 30, 40, 50]
print(sampleList[-2])
print(sampleList[-4:-1])

a1 = [2, 4, 6]
b1 = [0,1,9]
c = a1+b1
print(c)
print(c[::2])

aList = [4, 8, 12, 16]
aList[1:4] = [20, 24, 28]
print(aList)

list1 = [1, 2, 3]
list2 = [4, 5, 6]
list1.extend(list2)
print(list1)