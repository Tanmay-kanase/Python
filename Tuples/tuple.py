thistuple = ("apple",)
print(type(thistuple))

thistuple = (1)
list = [1]
listA = [1,]
print(type(thistuple))
print(type(list))
print(type(listA))
print(listA)

# x = ("Apple" , "Banana", "Cherry")
# y = list(x)
# y[1] = "Kiwi"
# x = tuple(y)
# print(x)


fruits = ("apple", "banana", "cherry", "Strawberry")

(green, *yellow) = fruits

print(green)
print(yellow)
# print(red)

fruits = ("apple", "banana", "cherry" , 1, 1.0)
mytuple = fruits * 20

print(mytuple)