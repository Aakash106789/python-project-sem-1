contacts = {}

while True:
    print("\n--- Simple Contact Book ---")
    print("1. Add | 2. Search | 3. List | 4. Delete | 5. Exit")
    choice = input("Enter choice (1-5): ").strip()

    if choice == "1":
        name = input("Enter name: ").strip().title()
        phone = input("Enter phone: ").strip()
        contacts[name] = phone
        print(f"Saved: {name}")

    elif choice == "2":
        q = input("Search name: ").strip().lower()
        found = [n for n in contacts if q in n.lower()]
        for n in found:
            print(f"{n}: {contacts[n]}")
        if not found:
            print("Contact not found.")

    elif choice == "3":
        if not contacts:
            print("Contact book is empty.")
        for n in sorted(contacts.keys()):
            print(f"{n}: {contacts[n]}")

    elif choice == "4":
        name = input("Enter name to delete: ").strip().title()
        if contacts.pop(name, None) is not None:
            print(f"Deleted: {name}")
        else:
            print("Contact not found.")

    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Enter 1-5.")