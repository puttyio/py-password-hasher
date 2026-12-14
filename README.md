# py-password-hasher

Python Password Hasher

A simple Python script I built to practice how websites safely verify passwords without saving them in plain text.

What It Does

When you run the script, it asks you to create a password and immediately scrambles it into a one-way SHA-256 hash. Instead of storing your actual password, the program only keeps that scrambled hash. To unlock it, the script scrambles your login attempt the exact same way and checks if the two hashes match.

How to Run It

Make sure you have Python installed on your computer, then run the script from your terminal:
bash
python password_hasher.py
Use code with caution.

What I Learned

Building this project helped me understand how to use Python's built-in hashlib module and why one-way cryptographic hashing is much safer than storing plain text passwords.
