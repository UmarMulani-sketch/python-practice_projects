#9. Challenge: Take a full name like "Mohammad Umar" and print only the first name.
# Hint: find(" ") gives the position of the space, and then you can slice up to it.

fname = input("Enter your Full name: ")
space= fname.find(" ")
if space == -1:
    print("First name -->", fname)    # no space, so the whole thing is the first name
else:
    print("First name -->", fname[:space])

