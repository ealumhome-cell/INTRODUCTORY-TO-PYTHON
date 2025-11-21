# travel.py

# Create a tuple called "travel_bag" with at least 5 items
travel_bag = ("shirt", "socks", "pants", "toothbrush", "book", "shoes")

# Print the SECOND and FOURTH items in your bag.
# Tuple indices start at 0, so index 1 is the second item and index 3 is the fourth.
print(f"The second item is: {travel_bag[1]}")
print(f"The fourth item is: {travel_bag[3]}")

# Check if "shoes" is in your travel bag
if "shoes" in travel_bag:
    print("You are ready to walk!")
else:
    print("You forgot your shoes!!!")

# Make a new tuple called "essentials" with 3 must-have items.
essentials = ("passport", "wallet", "keys")

# Combine both tuples into one called "final_bag"
final_bag = travel_bag + essentials

# Print how many total items you now have using len()
print(f"You now have {len(final_bag)} items in your final bag.")

# Print the last item in your "final_bag"
# Using a negative index like -1 accesses the last item in the tuple.
print(f"The last item in your final bag is: {final_bag[-1]}")