import json

FILE = "passwords.json"

# Load data
def load_data():
    try:
        with open(FILE, "r") as file:
            return json.load(file)
    except:
        return {}

# Save data
def save_data(data):
    with open(FILE, "w") as file:
        json.dump(data, file)

# Add password
def add_password():
    data = load_data()

    site = input("Enter website: ")
    username = input("Enter username: ")
    password = input("Enter password: ")

    data[site] = {
        "username": username,
        "password": password
    }

    save_data(data)
    print("Password saved successfully!")

# View password
def view_password():
    data = load_data()

    site = input("Enter website name: ")

    if site in data:
        print("\n--- DETAILS ---")
        print("Username:", data[site]["username"])
        print("Password:", data[site]["password"])
    else:
        print(" No data found!")

# Delete password
def delete_password():
    data = load_data()

    site = input("Enter website to delete: ")

    if site in data:
        del data[site]
        save_data(data)
        print(" Deleted successfully!")
    else:
        print(" Not found!")

# Main menu
while True:
    print("\n===== PASSWORD MANAGER =====")
    print("1. Add Password")
    print("2. View Password")
    print("3. Delete Password")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_password()
    elif choice == "2":
        view_password()
    elif choice == "3":
        delete_password()
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")