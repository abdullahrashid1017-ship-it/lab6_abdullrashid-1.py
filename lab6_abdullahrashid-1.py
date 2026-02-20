"""
Program Name: Lab 6 - User Login System
Author: Abdullah Rashid
Purpose: Simulates a user login system using a dictionary of usernames and passwords.
         Validates username, then validates password (up to 3 attempts). Assigns a
         security level based on the user ("Guest" for guest, "Security Level 1" for others).
Starter Code: None (written from scratch)
Date: February 17, 2026
"""

# Dictionary storing usernames (keys) and passwords (values)
users = {
    "guest": "guest",
    "gwalters": "S3curePass!",
    "arashid": "CSCC2026!",
    "jsmith": "PythonR0cks!"
}

username = input("Enter username: ").strip()

# Validate username
if username not in users:
    print("User not found. Exiting.")
else:
    # Validate password (3 tries)
    attempts_left = 3
    while attempts_left > 0:
        password = input("Enter password: ").strip()

        if password == users[username]:
            # Assign security level
            if username == "guest":
                security_level = "Guest access"
            else:
                security_level = "Security Level 1"

            print(f"\nWelcome, {username}. You have {security_level}.")
            break
        else:
            attempts_left -= 1
            if attempts_left > 0:
                print(f"Access Denied. Attempts left: {attempts_left}")
            else:
                print("Too many failed attempts. Account locked.")