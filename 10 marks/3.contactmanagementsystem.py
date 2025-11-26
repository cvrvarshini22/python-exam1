contacts = []  


def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone: ")
    email = input("Enter Email: ")
    contacts.append(name + "," + phone + "," + email)
    print("Contact Added Successfully")
def view_all():
    if not contacts:
        print("No contacts found!")
    else:
        print("\n--- CONTACT LIST ---")
        for c in contacts:
            print(c)
def search_contact():
    name = input("Enter Name to Search: ")
    found = False
    for c in contacts:
        if c.lower().startswith(name.lower()):
            print("Contact Found:", c)
            found = True
    if not found:
        print("Contact Not Found")
def update_contact():
    name = input("Enter Name to Update: ")
    for i in range(len(contacts)):
        n, p, e = contacts[i].split(",")
        if n.lower() == name.lower():
            new_phone = input("Enter New Phone: ")
            new_email = input("Enter New Email: ")
            contacts[i] = n + "," + new_phone + "," + new_email
            print("Contact Updated Successfully")
            return
    print("Contact Not Found")
def delete_contact():
    name = input("Enter Name to Delete: ")
    for c in contacts:
        if c.lower().startswith(name.lower()):
            contacts.remove(c)
            print("Contact Deleted Successfully")
            return
    print("Contact Not Found")
def count_contacts():
    print("Total Contacts:", len(contacts))
def check_contact():
    name = input("Enter Name to Check: ")
    exists = any(c.lower().startswith(name.lower()) for c in contacts)
    if exists:
        print("Contact Exists")
    else:
        print("Contact Does Not Exist")
def show_alphabetically():
    if not contacts:
        print("No contacts found!")
    else:
        sorted_contacts = sorted(contacts, key=lambda x: x.split(",")[0].lower())
        print("\n--- CONTACT LIST (Alphabetically) ---")
        for c in sorted_contacts:
            print(c)
def save_to_file():
    with open("contacts.txt", "w") as file:
        for c in contacts:
            file.write(c + "\n")
    print("Contacts Saved to File Successfully")
def load_from_file():
    try:
        with open("contacts.txt", "r") as file:
            for line in file:
                contacts.append(line.strip())
        print("Contacts Loaded Successfully")
    except FileNotFoundError:
        print("No saved contacts found!")
while True:
    print("\n=== CONTACT BOOK MENU ===")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Total Contacts")
    print("7. Check Contact Exists")
    print("8. Show Contacts Alphabetically")
    print("9. Save Contacts to File")
    print("10. Load Contacts from File")
    print("11. Exit")

    choice = input("Enter your choice: ")

    if choice == "1": add_contact()
    elif choice == "2": view_all()
    elif choice == "3": search_contact()
    elif choice == "4": update_contact()
    elif choice == "5": delete_contact()
    elif choice == "6": count_contacts()
    elif choice == "7": check_contact()
    elif choice == "8": show_alphabetically()
    elif choice == "9": save_to_file()
    elif choice == "10": load_from_file()
    elif choice == "11":
        print("Exiting Contact Book...")
        break
    else:
        print("Invalid Choice! Try Again.")
