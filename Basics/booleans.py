print(10 > 9)
print(10 == 10)
print(10 < 9)

a = 10

if(11 > a):
    print("a is grater than 10")
else: 
    print("a is smaller than 10")    
x = 0
y = 15

print(bool(x))
print(bool(y))    


class MyClass():
    def __len__(self):
        return 2
myobj = MyClass()
print(bool(myobj))    
s = 10
x = 5
x = x >> 3
print(x)
print(isinstance(s , int))
numbers = [1, 2, 3, 4, 5]

if (count := len(numbers)) > 3:
    print(f"List has {count} elements")

num = 6

day = "Fri" if num == 5 else "Sat" if num == 6 else "Sun" if num == 7 else "weekday"

print(day)