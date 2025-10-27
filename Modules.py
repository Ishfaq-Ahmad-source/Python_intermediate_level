"""Modules: Module is a single python file containing python code. It can include functions, classes
and variables that can be reused in other programs
 """
def say_hello(name): # this is a simple function named "say_hello"
    return f"Hello, {name}"   # returns the string instead of printing it
greeting = say_hello("Ishfaq")   # call the function
print(greeting)                  # print the returned value
