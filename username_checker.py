#Take a username and check these rules, printing a specific message for each failure and Valid username if all pass:
# Length must be between 5 and 12 characters.
# It must not contain spaces (use count(" ")).
# It must not be "admin".

uname = input("Enter a ursername: ")

if(len(uname) < 5 or len(uname) > 12):
    print("Username must be between 5 to 12 charecters")
elif(uname.count(" ") >= 1):
    print("Username must not contain spaces")
elif(uname == "admin"):
    print("Username must not be admin")
else:
    print("valid username")

