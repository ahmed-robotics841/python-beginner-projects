# Contacts Book - مشروع دفتر التليفونات
# 【entity-Ahmed Hamada¦canonical_name=Ahmed Hamada】 - Harbin Engineering University

contacts = {
    "zyad": "01000000001",
    "ibrahim": "01000000002",
    "ali": "01000000003",
    "omar": "01000000004",
    "sara": "01000000005",
}

print("Welcome to Contacts Book!")
print("========================")

while True:
    print("\nChoose what you want to do:")
    print("1 - Search for a contact")
    print("2 - Add a new contact")
    print("3 - Delete a contact")
    print("4 - Show all contacts")
    print("5 - Exit")

    choice = input("Enter your choice (1-5): ")

# 1 - Search
    if choice == "1":
        search = input("Enter name: ").lower()
        if search in contacts:
            print(f"Number of {search} is: {contacts[search]}")
        else:
            print("Not found!")
            add_it = input("Do you want to add it? (yes/no): ").lower()
            if add_it == "yes":
                number = input("Enter his number: ")
                contacts[search] = number
                print(f"{search} added successfully!")

   # 2 - Add new contact
    elif choice == "2":
        name = input("Enter new name: ").lower()
        if name in contacts:
            print("This name already exists!")
        else:
            number = input("Enter his number: ")
            contacts[name] = number
            print(f"{name} added successfully!")

    # 3 - Delete contact
    elif choice == "3":
        name = input("Enter name to delete: ").lower()
        if name in contacts:
            del contacts[name]
            print(f"{name} deleted successfully!")
        else:
            print("Not found!")

    # 4 - Show all contacts
    elif choice == "4":
        print("\n--- All Contacts ---")
        for name, number in contacts.items():
            print(f"{name} : {number}")
        print(f"Total contacts: {len(contacts)}")

    # 5 - Exit
    elif choice == "5":
        print("Goodbye! See you soon.")
        break

    else:
        print("Wrong choice! Please enter 1 to 5.")
