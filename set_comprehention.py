my_list = [1, 2, 3, 2]
your_list = [10, 20, 30, 10]
their_list = [100, 200, 300, 100]

# Set comprehension: curly braces {} with no colons produce a set (unique values, unordered)
combined_sums = {a + b + c for a, b, c in zip(my_list, your_list, their_list)}
print("Unique combined sums:", combined_sums)

# Filtered set comprehension: only keep items from my_list greater than 1
filtered_unique = {x * 10 for x in my_list if x > 1}
print("Filtered unique values:", filtered_unique)

# TODO: Try a dict comprehension or set intersection/union next
a=[1,2,3]
my_dict = {num :num*2 for num in a}
print(my_dict)
