import json
import os
File_path = r"C:\Users\prade\Desktop\program\Python Project\Contact.json"
address_book = []


def save_contact():
    with open(File_path, "w") as f:
        json.dump(address_book, f, indent=4)


def load_contact():
    if os.path.exists(File_path):
        with open(File_path, "r") as f:
            address_book.extend(json.load(f))


def create_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    address = input("Enter address: ")
    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }
    address_book.append(contact)
    print("Contact added successfully!")
    enter_to_get_past()


def delete_contact():
    if len(address_book) == 0:
        print("No contacts to delete.")
    else:
        print("\n")
        print("Contacts:")
        for i in range(1, len(address_book)+1):
            print(f"[{i}] {address_book[i-1]['name']}")
        index = int(input("Enter the contact index to delete: "))
        if 0 <= index < len(address_book):
            deleted = address_book.pop(index-1)
            print(f"Deleted contact: {deleted['name']}")
        else:
            print("Invalid index! No contact deleted.")
    enter_to_get_past()


def find_contact():
    name_to_find = input("Enter the name to search: ")
    found = False
    for contact in address_book:
        if contact["name"].lower() == name_to_find.lower():
            print("\n")
            print("Contact found:")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("Address:", contact["address"])
            found = True
            break
    if not found:
        print("Contact not found.")
    print("-"*30)


def list_contacts():
    if len(address_book) == 0:
        print("No contacts to show.")
    else:
        print("\n")
        print("--- CONTACT LIST ---")
        index = 1
        for contact in address_book:
            print(f"[{index}] Name: {contact['name']}")
            print(f"    Phone: {contact['phone']}")
            print(f"    Email: {contact['email']}")
            print(f"    Address: {contact['address']}")
            print("--------------------")
            index += 1
        print("Total contacts:", len(address_book))


def enter_to_get_past():
    en = input("Press Enter")


def main():
    load_contact()
    while True:
        print("\n--- ADDRESS BOOK MENU ---")
        print("1. Create Contact")
        print("2. Delete Contact")
        print("3. Find Contact")
        print("4. List All Contacts")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            create_contact()
            save_contact()
        elif choice == "2":
            delete_contact()
            save_contact()
        elif choice == "3":
            find_contact()
            enter_to_get_past()
        elif choice == "4":
            list_contacts()
            enter_to_get_past()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please choose a valid option (1–5).")


if __name__ == "__main__":
    main()
