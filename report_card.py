report_card = {
    "name": "Ashton",
    "subject": "Itro to Python",
    "grades": (90, 85, 88)
}

# Print student's name and subject
print(f"Student Name: {report_card['name']}")
print(f"Subject: {report_card['subject']}")

# Calculate the average of the 3 grades
grades = report_card["grades"]
average = sum(grades) / len(grades)
print(f"Average Grade: {average:.2f}")

# Add a new key called "average" with the calculated result
report_card["average"] = average

# Print a message based on the average
if average >= 90:
    print("excellent")
elif 70 <= average <= 89:
    print("good job")
else:
    print("needs improvement!")

# Remove the "subject" key and print the updated dictionary
del report_card["subject"]
print(f"Updated Report Card: {report_card}")