# if -> checks the condition
# if elif -> (else if) checks another condition if the first one is False
# else -> runs if all other conditions are False

x = 12

if x > 0:
    print("x is positive")
elif x == 0:
    print("x is zero")
else:
    print("x is negative")
# Short hand if statement - writing it all in one line

if x > 5: print("x is greaterthan 5")

# Short hand if...Else

print("even") if x % 2 == 0 else print("odd")