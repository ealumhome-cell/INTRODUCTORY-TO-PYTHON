# Define the correct password
correct_password = "secret123"

# Start an infinite loop that continues until the correct password is entered
while True:
    # Ask the user to enter a password
    user_input = input("Enter the password: ")

    # Check if the user's input matches the correct password
    if user_input == correct_password:
        # If it matches, print "Access Granted" and break the loop
        print("Access Granted")
        break  # Exit the while loop
    else:
        # If it doesn't match, print the error message and the loop continues
        print("WRONG! Try Again!")