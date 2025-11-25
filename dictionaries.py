# Dictionaries store data in KEY:VALUE pairs {}

students = {
    "name": "Ashton",
    "age": 45,
    "major": "data systems engineer"
}

print(students)

# Accessing items
print(students["name"])      # Access by key
print(students.get("major")) # Access another way (.get)

# Add new item
students["graduation_year"] = 2025
print(students)

# Changing Values
students["age"] = 45
print(students)

# Remove item
students.pop("major") # Removes major
print(students)

# Check if KEY exists
if "height" in students:
    print("Key 'name' is in the dictionary")

# Nested dictionary
stuedents = {
    "student1": {"name": "ashton", "age": 45},
    "student2": {"name": "john", "age": 42}
}
print(stuedents["student1"]["name"]) # Access nested value