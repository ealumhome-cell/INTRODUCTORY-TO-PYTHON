# Sets are UNORDERED, UNINDEXED, and have NO DUPLICATE

fruits = {"orange", "pineapple", "grapes"}
print(fruits)

# NO DUPLICATES
fruits= {"orange", "pineapple", "grapes"}
print(fruits)

# check if item exist
print("orange" in fruits)

# Add item
fruits.add("apple")
print(fruits)

# Add multiple items
fruits.update(["dragon fruit", "avacado"])
print(fruits)

# remove item
fruits.remove("banna")
print(fruits)

# If you're not sure an item exists, use discard() to avoid errors
fruits.discard("lemon")

# Set operations (like math)
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1.union(set2))         # Combine both with no duplicates
print(set1.intersection(set2))  # Common elements (returns dupicates)
print(set1.difference(set2))    # Non 