import hashlib


def scramble(text):
    return hashlib.sha256(text.encode()).hexdigest()


# 1. Set the password
password = input("Create a password: ")
saved_hash = scramble(password)
print("Saved safely as:", saved_hash)

# 2. Check the password
guess = input("\nEnter password to unlock: ")

if scramble(guess) == saved_hash:
    print("Access granted!")
else:
    print("Wrong password!")
