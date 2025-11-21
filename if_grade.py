
try:
    score_input = input("Enter a number from 1-100: ")
    score = int(score_input)

    # Optional: Add validation to ensure the number is within the 1-100 range
    if not (1 <= score <= 100):
        print("Error: Please enter a number strictly between 1 and 100.")
    else:
        # 2-5. Determine the grade based on the score using if-elif-else statements
        if score >= 90:
            print("Grade: A")
        elif 80 <= score <= 89:
            print("Grade: B")
        elif 70 <= score <= 79:
            print("Grade: C")
        else:
            print("Grade: F")

        passed = score >= 70

        if passed:
            print("congratulations!")
        else:
            print("Try Again")

except ValueError:
    print("Error: Invalid input. Please enter a whole number.")