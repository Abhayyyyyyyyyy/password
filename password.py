import json
import random
import string
from cryptography.fernet import Fernet
import pyperclip

# Load or create encryption key
try:
    with open("key.key", "rb") as key_file:
        key = key_file.read()
except FileNotFoundError:
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

cipher = Fernet(key)

# Load passwords
try:
    with open("passwords.json", "r") as file:
        encrypted_data = json.load(file)
        passwords = {acc: cipher.decrypt(pw.encode()).decode() for acc, pw in encrypted_data.items()}
except FileNotFoundError:
    passwords = {}

# Save passwords
def save_passwords():
    encrypted_data = {acc: cipher.encrypt(pw.encode()).decode() for acc, pw in passwords.items()}
    with open("passwords.json", "w") as file:
        json.dump(encrypted_data, file, indent=4)

# Generate a random password
def generate_password(length=12):
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))

# Add new password
def add_password():
    account = input("Enter account name: ")
    choice = input("Generate password? (y/n): ")
    if choice.lower() == "y":
        password = generate_password()
        print(f"Generated password: {password}")
    else:
        password = input("Enter your password: ")
    passwords[account] = password
    save_passwords()
    print(f"Password saved for {account}!")

# View all passwords
def view_passwords():
    if not passwords:
        print("No passwords saved!")
    else:
        for account in passwords:
            print(f"- {account}")

# Search password for an account
def search_password():
    account = input("Enter account name to search: ")
    if account in passwords:
        print(f"Password for {account}: {passwords[account]}")
        copy = input("Copy password to clipboard? (y/n): ")
        if copy.lower() == "y":
            pyperclip.copy(passwords[account])
            print("Password copied to clipboard!")
    else:
        print("Account not found!")

# Menu
def menu():
    while True:
        print("\n--- Password ---")
        print("1. View accounts")
        print("2. Add password")
        print("3. Search password")
        print("4. Exit")
        choice = input("Choose: ")
        if choice == "1":
            view_passwords()
        elif choice == "2":
            add_password()
        elif choice == "3":
            search_password()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    menu()
