# party.py

# Create the two sets
invited_friends = {"Alex", "Sam", "Leo", "Mina"}
rsvped = {"Mina", "Sam", "Jordan"}

# Print everyone who was invited (union of invited_friends and rsvped, as anyone RSVPing was also invited)
# A more precise interpretation of "everyone invited" is just the original invited_friends set
print(f"Everyone who was invited: {invited_friends | rsvped}")
# Note: The union `invited_friends | rsvped` includes all unique names from both lists.

# Print everyone who said they're going (rsvped)
print(f"Everyone who said they're going: {rsvped}")

# Print those who haven't replied yet (difference between invited and rsvped)
# These are people in invited_friends who are not in rsvped
haven_t_replied = invited_friends - rsvped
print(f"Those who haven't replied yet: {haven_t_replied}")

# Add two new names to invited_friends
invited_friends.add("Chris")
invited_friends.add("Jamie")
print(f"\nUpdated invited friends list: {invited_friends}")

# One of the people canceled - remove them from rsvped.
rsvped.remove("Jordan")
print(f"Updated rsvped list after a cancellation: {rsvped}")

# Print how many total confirmed guests are attending.
# The number of confirmed guests is the length of the rsvped set.
print(f"Total number of confirmed guests attending: {len(rsvped)}")

# Check if "Leo" is still coming - print a message depending on the result.
if "Leo" in rsvped:
    print("Leo is coming to the party!")
else:
    print("Leo is not currently listed as attending.")
