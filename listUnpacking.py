
# List Unpacking (Lecture 318)

# 1. Exact unpacking: number of variables matches list length
a, b, c = [1, 2, 3]
print("Exact unpacking:", a, b, c)

# 2. Star (*) unpacking captures remaining items into a list
first, second, third, *other, last = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print("first:", first)
print("second:", second)
print("third:", third)
print("other (remaining items as a list):", other)
print("last:", last)

# 3. Unpacking works with tuples and strings too (any iterable)
x, y, *rest = ('apple', 'banana', 'cherry', 'date')
print("Tuple unpacking:", x, y, rest)


#zip
my_list=[1,2,3]
your_list=(10,20,30)
their_list=[100,200,300]
print(list(zip(my_list,your_list,their_list)))
#map and reduce for tomorrow
#and a new comment

#reduce
from functool import reduce
def accumulator(acc, item):
    print(acc, item)
    return acc + item
print(reduce(accumilator,my_list,0))
