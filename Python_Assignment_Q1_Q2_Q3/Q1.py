# Q1.py
# Username Validation System

username = input("Enter username: ")

# Check spaces first so a spaces-only username gets the specific reason.
if username.strip() == "":
    print("Invalid Username: Username must not contain only spaces.")
elif len(username) < 5:
    print("Invalid Username: Must contain at least 5 characters.")
elif username.lower() == "admin":
    print("Invalid Username: 'admin' is not allowed.")
else:
    print("Valid Username")

# Test cases:
# Anjali123 -> Valid Username
# abc       -> Invalid: Must contain at least 5 characters.
# " "       -> Invalid: Username must not contain only spaces.
# ADMIN     -> Invalid: 'admin' is not allowed.
