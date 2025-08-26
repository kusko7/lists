# 1. Create an empty list
my_list = []  # see how .append() works :contentReference[oaicite:0]{index=0}

# 2. Append the elements 10, 20, 30, 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
# append() adds items to the end of a list :contentReference[oaicite:1]{index=1}

# 3. Insert the value 15 at the second position (index 1)
my_list.insert(1, 15)
# insert(index, item) adds an element at the specified index :contentReference[oaicite:2]{index=2}

# 4. Extend my_list with another list: [50, 60, 70]
my_list.extend([50, 60, 70])
# extend() appends all elements from an iterable (like a list) :contentReference[oaicite:3]{index=3}

# 5. Remove the last element from my_list
my_list.pop()
# pop() with no arguments removes and returns the last element :contentReference[oaicite:4]{index=4}

# 6. Sort my_list in ascending order
my_list.sort()
# list.sort() sorts the list in place

# 7. Find and print the index of the value 30 in my_list
index_of_30 = my_list.index(30)
print("Index of 30 in my_list is:", index_of_30)
# .index(value) returns the first occurrence index of value
