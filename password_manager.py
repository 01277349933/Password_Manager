import json
import os
from cryptography.fernet import Fernet
import base64
import hashlib

DATA_FILE = "passwords.json"

def generate_key(master_password):
    key = hashlib.sha256(master_password.encode()).digest()
    return base64.urlsafe_b64encode(key)

def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as file:
        return json.load(file)

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file)

def add_password(fernet):
    site = input("Enter site: ")
    username = input("Enter username: ")
    password = input("Enter password: ")

    data = load_data()
    encrypted_password = fernet.encrypt(password.encode()).decode()

    data[site] = {"username": username, "password": encrypted_password}
    save_data(data)
    print("Saved successfully!")

def get_password(fernet):
    site = input("Enter site: ")
    data = load_data()

    if site in data:
        decrypted = fernet.decrypt(data[site]["password"].encode()).decode()
        print("Username:", data[site]["username"])
        print("Password:", decrypted)
    else:
        print("Not found!")

def delete_password():
    site = input("Enter site: ")
    data = load_data()

    if site in data:
        del data[site]
        save_data(data)
        print("Deleted!")

def main():
    master_password = input("Enter master password: ")
    key = generate_key(master_password)
    fernet = Fernet(key)

    while True:
        print("\n1. Add\n2. Get\n3. Delete\n4. Exit")
        choice = input("Choose: ")

        if choice == "1":
            add_password(fernet)
        elif choice == "2":
            get_password(fernet)
        elif choice == "3":
            delete_password()
        elif choice == "4":
            break

if __name__ == "__main__":
    main()
