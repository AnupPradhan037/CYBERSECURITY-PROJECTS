import hashlib
import os
import json

USER_FILE = "users.json"

# Load users from file
def load_users():
    if not os.path.exists(USER_FILE):
        return {}
    with open(USER_FILE, "r") as f:
        return json.load(f)

# Save users to file
def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f)

# Hash password using SHA-256
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Register new user
def register():
    users = load_users()
    username = input("Choose a username: ")
    if username in users:
        print("Username already exists.")
        return
    password = input("Choose a password: ")
    users[username] = hash_password(password)
    save_users(users)
    print("Registration successful!")

# Login existing user
def login():
    users = load_users()
    username = input("Username: ")
    password = input("Password: ")
    if username in users and users[username] == hash_password(password):
        print("Login successful! Welcome,", username)
    else:
        print("Invalid username or password.")

# Main menu
def main():
    while True:
        print("\n==== Login System ====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
