# 1. create a list with 6 random words from 2 to 8 letters each
words = ["alpha", "bravo", "foxtrot", "gray", "orange", "by"]
count = 0

# 2. use a for loop to go through each word
for word in words:
    # 3. count how many words have 5 or more letters(hint: len())
    if len(word) >= 5:
        count += 1

# 4. print the result
print(f"The number of words with 5 or more letters is: {count}")