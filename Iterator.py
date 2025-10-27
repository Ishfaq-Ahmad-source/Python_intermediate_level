"""Iterator: Iterator enable us to traverse the collections like list, tuple. It has two types:-
1. __iter__ this method returns the iterator itself.
2. __next__ this method returns the next item from the iterator.
"""
id_no = [12,34,45,56,67,78,83]
my_iter = iter(id_no)
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))

class Counter:
    def __init__(self):
        self.num = 1

    def __iter__(self):
        return self
    def __next__(self):
        if self.num <= 3:
            val = self.num
            self.num += 1
            return val
        else:
            raise StopIteration
# Using __next__
c = Counter()
print(next(c))  # 1
print(next(c))  # 2
print(next(c))  # 3
