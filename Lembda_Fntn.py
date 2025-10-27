"""Lambda Function: Lambda function is a small,anonymous function defined in a
single line using lambda keyword. It's primarily used for short one time operation
and is often passed as an argument to higher order function like map(),
 filter() and reduce(). """
double = lambda x: x * 3
cube = lambda x: x ** 6
add = lambda x, y: x + y
div = lambda x, y: x / y
modul =  lambda x, y: x % y
avg = lambda x, y , z: (x + y + z)/2

print("The Double is: ",double(56))
print("The cube is: ",cube(3))
print("The Add is: ",add(40,28))
print("The div is: ",div(23,53))
print("The Modul is: ",modul(23,643))
print("the avg is: ", avg(34,53,63))

# Map Function
def cube(x):
    return x * 5
print("The Cube is: ",cube(5))
print("The div is: ",div(6, 4))
print("The Mod is: ", modul(8,7))
print("The avg is: ",avg(44,73,36))

# Map function
li = [1,3,5,2,6,8,7,9]
newli = list(map(cube, li))
print(newli)

# Fileter Function
def filter_function(a):
    return a <= 20
new_1li = list(filter(filter_function, newli))
print(new_1li)

# Reduce Function
from functools import reduce
lst = [1,2,3,4,5,6,7,8,9]
num = reduce(lambda x,y: x+y, lst)
num1 = reduce(lambda x,y: x*y, lst)
print(num)
print(num1)
