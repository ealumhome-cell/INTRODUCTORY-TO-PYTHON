# WHILE LOOPS
# A while loops repeats a block of code as long as a condition is true
# Be carefull- if the condition never becomes false, you will get an INFONITE loop

count - 1

while count <= 5:
    print("Count is: ",count)
    count += 1 # Assignment operator which adds one until it equals to 5

print("---------------------------------------------")

# using break to stop the loop 

count = 1

while count <= 10:
    if count == 5:
        print("Break at 5!")
        break      # exits loop early
    print(count)
    count += 1
        