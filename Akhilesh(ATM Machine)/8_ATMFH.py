import json
import os

# -------------------- File Utilities --------------------

def load_users():
    if not os.path.exists("users.json"):
        return {}
    with open("users.json", "r") as f:
        return json.load(f)

def save_users(users):
    with open("users.json", "w") as f:
        json.dump(users, f, indent=4)

# -------------------- User Functions --------------------

def create_user(users):
    username = input("Enter new username: ").lower()
    if username in users:
        print("Username already exists!\n")
        return
    pin = input("Set a 4-digit PIN: ")
    users[username] = {"pin": pin, "balance": 0.0}
    save_users(users)
    print(f"User '{username}' created successfully!\n")

def login(users):
    for attempt in range(3):
        username = input("Enter username: ").lower()
        pin = input("Enter PIN: ")
        if username in users and users[username]['pin'] == pin:
            print(f"\nWelcome, {username}!\n")
            return username
        else:
            print("Incorrect username or PIN.\n")
    print("Too many failed attempts. Try again later.\n")
    return None

# -------------------- ATM Functions --------------------

def check_balance(users, username):
    print(f"\nYour balance is: ${users[username]['balance']:.2f}\n")

def deposit(users, username):
    try:
        amount = float(input("Enter amount to deposit: $"))
        if amount <= 0:
            print("Amount must be greater than zero.\n")
        else:
            users[username]['balance'] += amount
            save_users(users)
            print(f"${amount:.2f} deposited successfully.\n")
    except ValueError:
        print("Invalid amount.\n")

def withdraw(users, username):
    try:
        amount = float(input("Enter amount to withdraw: $"))
        if 0 < amount <= users[username]['balance']:
            users[username]['balance'] -= amount
            save_users(users)
            print(f"${amount:.2f} withdrawn successfully.\n")
        else:
            print("Insufficient balance or invalid amount.\n")
    except ValueError:
        print("Invalid amount.\n")

def change_pin(users, username):
    old_pin = input("Enter current PIN: ")
    if users[username]['pin'] == old_pin:
        new_pin = input("Enter new 4-digit PIN: ")
        users[username]['pin'] = new_pin
        save_users(users)
        print("PIN changed successfully.\n")
    else:
        print("Incorrect current PIN.\n")

# -------------------- Main Menu --------------------

def show_menu():
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Change PIN")
    print("5. Logout")

def main():
    users = load_users()

    while True:
        print("\n--- Welcome to Python ATM ---")
        print("1. Login")
        print("2. Create New User")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            username = login(users)
            if username:
                while True:
                    show_menu()
                    option = input("Choose an option (1-5): ")
                    if option == "1":
                        check_balance(users, username)
                    elif option == "2":
                        deposit(users, username)
                    elif option == "3":
                        withdraw(users, username)
                    elif option == "4":
                        change_pin(users, username)
                    elif option == "5":
                        print(f"Goodbye, {username}!\n")
                        break
                    else:
                        print("Invalid option. Try again.\n")
        elif choice == "2":
            create_user(users)
        elif choice == "3":
            print("Thanks for using Python ATM. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

# Run the program
main()
