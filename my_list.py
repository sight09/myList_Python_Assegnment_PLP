# Create an empty list
my_list = []
print("Step 1 (empty list):", my_list)

# Append elements
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print("Step 2 (after appending 10, 20, 30, 40):", my_list)

# Insert 15 at the second position (index 1)
my_list.insert(1, 15)
print("Step 3 (after inserting 15 at index 1):", my_list)

# Extend with another list
my_list.extend([50, 60, 70])
print("Step 4 (after extending with [50, 60, 70]):", my_list)

# Remove the last element
my_list.pop()
print("Step 5 (after removing last element):", my_list)

# Sort in ascending order
my_list.sort()
print("Step 6 (after sorting):", my_list)

# Find and print the index of 30
index_of_30 = my_list.index(30)
print("Step 7 (index of 30):", index_of_30)
