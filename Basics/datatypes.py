import random 

print(random.randrange(1,10))

a = 1j
b = 5
c = 4.5
d = ["Apple" , "Cherry" , "Banana"]
e = "Hello World"
f = ("This is tuple" , "fifty" , "Hello")
g = range(7)
h = frozenset({"Apple" , "Banana" , "Cherry"})
i = None
j = b"Hello"

for i in [a,b,c,d,e,f,g,h,i,j]:
    print(type(i))

x = range(12)
print(x)    
