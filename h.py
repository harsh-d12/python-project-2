class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def __str__(self):
        return f"Name: {self.name}, Phone: {self.phone}, Email: {self.email}"

class ContactList:
    def __init__(self):
        self.contacts = []

    def add_contact(self, name, phone, email):
        # Check if contact already exists
        for contact in self.contacts:
            if contact.name.lower() == name.lower():
                print(f"Error: Contact '{name}' already exists.")
                return False
        
        new_contact = Contact(name, phone, email)
        self.contacts.append(new_contact)
        print(f"Contact '{name}' added successfully.")
        return True

    def search_contact(self, query):
        results = []
        query = query.lower()
        for contact in self.contacts:
            if query in contact.name.lower() or query in contact.phone or query in contact.email.lower():
                results.append(contact)
        
        if results:
            print(f"\nFound {len(results)} contact(s):")
            for contact in results:
                print(contact)
        else:
            print("No contacts found matching that query.")

    def delete_contact(self, name):
        for i, contact in enumerate(self.contacts):
            if contact.name.lower() == name.lower():
                confirm = input(f"Are you sure you want to delete {name}? (y/n): ")
                if confirm.lower() == 'y':
                    del self.contacts[i]
                    print(f"Contact '{name}' deleted.")
                    return
        print(f"Contact '{name}' not found.")

    def update_contact(self, name):
        # Find the contact first
        target = None
        for contact in self.contacts:
            if contact.name.lower() == name.lower():
                target = contact
                break
        
        if not target:
            print(f"Contact '{name}' not found.")
            return

        print(f"Current info: {target}")
        print("Leave blank to keep current value.")
        
        new_name = input("New Name: ").strip()
        new_phone = input("New Phone: ").strip()
        new_email = input("New Email: ").strip()

        if new_name: target.name = new_name
        if new_phone: target.phone = new_phone
        if new_email: target.email = new_email
        
        print("Contact updated successfully.")

    def display_all(self):
        if not self.contacts:
            print("No contacts in the list.")
        else:
            print("\n--- Contacts List ---")
            for contact in self.contacts:
                print(contact)
            print("---------------------")

def main():
    app = ContactList()
    
    while True:
        print("\n=== CONTACTS APP ===")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Delete Contact")
        print("4. Update Contact")
        print("5. View All Contacts")
        print("6. Exit")
        
        choice = input("Choose an option (1-6): ")

        if choice == '1':
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            email = input("Email: ").strip()
            if name and phone:
                app.add_contact(name, phone, email)
            else:
                print("Name and Phone are required.")

        elif choice == '2':
            query = input("Search by name, phone, or email: ").strip()
            app.search_contact(query)

        elif choice == '3':
            name = input("Enter name to delete: ").strip()
            app.delete_contact(name)

        elif choice == '4':
            name = input("Enter name to update: ").strip()
            app.update_contact(name)

        elif choice == '5':
            app.display_all()

        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()