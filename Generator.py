"""Generator:Generators are special type of functions that allow us to create iterable sequence
of values. A generator function return a generate object, which can be used to generate the value
one by one as you iterate over it. Generators are powerful tools to work with large,complex datasets.
"""
def my_generator():
    for i in range(50):
        yield i
gen = my_generator()
print(next(gen))  # prints 0  out of 50
print(next(gen))  # prints 1  out of 50
print(next(gen))  # prints 2  out of 50
print(next(gen))  # prints 3  out of 50

for j in gen:   # generates the values till 50
    print(j)
