"""List_Comprehension: List comprehension are used for creating new\n
list from other iterables like lists,tuples,dictionaries,set and
 even an array and strings."""
lst = [i for i in range (10)]
print(lst)

lst = [i*i for i in range(20)]
print(lst)

lst = [i*i for i in range(30)if i%2==0]
print(lst)
