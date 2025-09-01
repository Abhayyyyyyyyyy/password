import json
import random
import string

# Load passwords from file
try:
    with open("passwords.json", "r") as file:
        passwords = json.load(file)
except FileNotFoundError:
    passwords = {}

# Save passwords to file
def save_passwords():
    with open("passwords.json", "w") as file:
        json.dump(passwords, file, indent=4)

# Generate a random password
def generate_password(length=12):
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))

# Add new password
def add_password():
    account = input("Enter account name: ")
    choice = input("Do you want a generated password? (y/n): ")
    if choice.lower() == 'y':
        password = generate_password()
        print(f"Generated password: {password}")
    else:
        password = input("Enter your password: ")
    passwords[account] = password
    save_passwords()
    print(f"Password saved for {account}!")

# View passwords
def view_passwords():
    if not passwords:
        print("No passwords saved!")
    else:
        for account, password in passwords.items():
            print(f"{account} : {password}")

# Menu
def menu():
    while True:
        print("\n--- Password ---")
        print("1. View passwords")
        print("2. Add password")
        print("3. Exit")
        choice = input("Choose: ")
        if choice == "1":
            view_passwords()
        elif choice == "2":
            add_password()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    menu()
