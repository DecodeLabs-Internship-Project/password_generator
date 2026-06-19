
import random
import string

user_password = int(input("Enter a password length: "))

if user_password < 8:
    print("Password length should be at least 8 characters.")
else:
    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(user_password):
        password += random.choice(characters)

    print("Your password is:", password)