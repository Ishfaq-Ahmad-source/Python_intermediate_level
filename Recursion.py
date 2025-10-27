# Recursion: When ia function call itself is called recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)
print(factorial(5)) # 5*4*3*2*1*0
print(factorial(6)) # 6*5*4*3*2*1*0

