# It is just a block of code which only runs when its called

# Simple function without parameters
def my_function(): #This is the function
    print("this is my function")

my_function() # calling the function

def other_function():
    print("this is my function")
other_function()

# Functions with parameters
def print_full_name(fname, last_name):
    print(f"This name is: {fname} {last_name}")

ful_name = print_full_name("Ashton", "Ealum")

def full_name(fname, lname):
    return f"{fname} {lname}"

name = full_name("Ashton", "Ealum")
print(name)

# MINI CHALLENGE 5
def subtraction(a, b):
  """
  Subtracts the second number from the first number.
  """
  result = a - b
  return result

# Assign the function to a variable and pass two numbers
# In this example, 10 is subtracted by 4
subtraction_result = subtraction(10, 4)

# Print the variable
print(subtraction_result)

