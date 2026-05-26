""" Final Project

Final Project: Address Book Application
Create a simple Address Book program in Python that allows the user to store, find, delete, and list contacts using lists and dictionaries.

Project Description
In this project, you will design a text-based Address Book Application.
The user will interact with a menu system to perform different actions.
Each contact will be represented by a dictionary containing personal information, and all contacts will be stored in a list.

Requirements
1. Data structure

The address book should be a list that contains dictionaries.
Each dictionary represents a single contact with these keys:
{
    "name": "",
    "phone": "",
    "email": "",
    "address": ""
}


2. Menu Options

--- ADDRESS BOOK MENU ---
1. Create Contact
2. Delete Contact
3. Find Contact
4. List All Contacts
5. Exit


3. Functional Requirements

Create Contact
Ask the user for name, phone, email, and address, then save the contact (as a dictionary) in the list.

Delete Contact
Ask for the contact name and remove it from the list if it exists.

Find Contact
Ask for a name and print the matching contact’s details.

List All Contacts
Print all contacts in a clean and readable format.

Exit
End the program with a goodbye message.
4. Example of contact structure

address_book = [
    {"name": "Alice", "phone": "123456789", "email": "alice@example.com", "address": "123 Main St"},
    {"name": "Bob", "phone": "987654321", "email": "bob@example.com", "address": "456 Park Ave"}
]


Example Output – Address Book Project (using list index)

Program Start

--- ADDRESS BOOK MENU ---
1. Create Contact
2. Delete Contact
3. Find Contact
4. List All Contacts
5. Exit


Option 1: Create Contact

Enter your choice: 1
Enter name: Alice Johnson
Enter phone: 123456789
Enter email: alice@example.com
Enter address: 12 Maple Street
Contact added successfully!

--- ADDRESS BOOK MENU ---
1. Create Contact
2. Delete Contact
3. Find Contact
4. List All Contacts
5. Exit


Create another one:

Enter your choice: 1
Enter name: Bob Smith
Enter phone: 987654321
Enter email: bob@example.com
Enter address: 45 Oak Avenue
Contact added successfully!

--- ADDRESS BOOK MENU ---
1. Create Contact
2. Delete Contact
3. Find Contact
4. List All Contacts
5. Exit

Option 4: List All Contacts


Enter your choice: 4

--- CONTACT LIST ---
[0] Name: Alice Johnson
    Phone: 123456789
    Email: alice@example.com
    Address: 12 Maple Street
--------------------
[1] Name: Bob Smith
    Phone: 987654321
    Email: bob@example.com
    Address: 45 Oak Avenue
--------------------
Total contacts: 2

Option 3: Find Contact


Enter your choice: 3
Enter the name to search: Bob Smith

Contact found:
Name: Bob Smith
Phone: 987654321
Email: bob@example.com
Address: 45 Oak Avenue


If the name doesn’t exist:

Enter your choice: 3
Enter the name to search: Charlie
Contact not found.



Option 2: Delete Contact


Enter your choice: 2
Enter the contact index to delete: 0
Deleted contact: Alice Johnson


Now if we list again:


Enter your choice: 4

--- CONTACT LIST ---
[0] Name: Bob Smith
    Phone: 987654321
    Email: bob@example.com
    Address: 45 Oak Avenue
--------------------
Total contacts: 1


If the user enters a wrong index:


Enter your choice: 2
Enter the contact index to delete: 5
Invalid index! No contact deleted.

Option 5: Exit


Enter your choice: 5
Goodbye!"""

address_book = []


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
        for i in range(len(address_book)):
            print(f"[{i}] {address_book[i]['name']}")
        index = int(input("Enter the contact index to delete: "))
        if 0 <= index < len(address_book):
            deleted = address_book.pop(index)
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
        index = 0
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
        elif choice == "2":
            delete_contact()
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
