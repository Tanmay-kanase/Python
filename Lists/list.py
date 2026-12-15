list = ["apple" , "banana" , "cherry" , "apple"]
listA = [1,2,3,4,6]
listB = [True, True, True]
listC = [1,"One",True, 1.0]
print(listC)
print(listA)
print(listB)
print(list)
print(type(list))
print(list[1])
print(listA[-1])
print(listC[1:])
print(list[-2:-1])


thislist = ["apple" , "cherry" , "banana"]
thislist.append("orange")
thislist.insert(1 , "chikoo")
newlist = ["mango" , "pineapple", "papaya", "peru"]
# thislist.extend(newlist)
newlist.remove("mango")
newlist.pop(1)
del newlist[0]
newlist.clear()
print(newlist)
print(thislist)

for x in range(len(thislist)):
    print(x , "1")
i = 0
while i < len(thislist):
    print(thislist[i])
    i = i + 1
thislist.sort()    
[print(x) for x in thislist]

num = [100 , 50, 65 , 82,23]
# num.sort(reverse = True)
def myFunc(n):
    return abs(n - 50)
num.sort(key = myFunc)    
print(num)