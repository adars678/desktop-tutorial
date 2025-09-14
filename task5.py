contacts={}

def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()
    address = input("Enter address: ").strip()

    contacts[name] = {"phone": phone, "email": email, "address": address}
    print(f" Contact '{name}' added successfully!")

def view_contacts():
    if not contacts:
        print(" No contacts found!")
        return
    print("\n--- Contact List ---")
    for name, info in contacts.items():
        print(f"{name} - {info['phone']}")

def search_contact():
    keyword = input("Enter name or phone to search: ").strip()
    found = False
    for name, info in contacts.items():
        if keyword.lower() in name.lower() or keyword == info['phone']:
            print("\n Contact Found:")
            print(f"Name: {name}")
            print(f"Phone: {info['phone']}")
            print(f"Email: {info['email']}")
            print(f"Address: {info['address']}")
            found = True
    if not found:
        print(" No contact found with that detail.")

def update_contact():
    name = input("Enter the name of the contact to update: ").strip()
    if name in contacts:
        print("Enter new details (leave blank to keep old value):")
        phone = input(f"Phone ({contacts[name]['phone']}): ").strip()
        email = input(f"Email ({contacts[name]['email']}): ").strip()
        address = input(f"Address ({contacts[name]['address']}): ").strip()

        if phone: contacts[name]['phone'] = phone
        if email: contacts[name]['email'] = email
        if address: contacts[name]['address'] = address

        print(f" Contact '{name}' updated successfully!")
    else:
        print(" Contact not found.")

def delete_contact():
    name = input("Enter the name of the contact to delete: ").strip()
    if name in contacts:
        del contacts[name]
        print(f"🗑 Contact '{name}' deleted successfully!")
    else:
        print(" Contact not found.")

def menu():
    while True:
        print("\n===== Contact Book Menu =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print(" Exiting Contact Book. Goodbye!")
            break
        else:
            print(" Invalid choice! Please enter 1-6.")
menu()