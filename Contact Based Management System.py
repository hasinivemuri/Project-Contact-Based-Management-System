                                                                      #PROJECT: CONTACT-BASED MANAGEMENT SYSTEM.....

class ContactManager():
    
    def __init__(self):
        self.contacts = {}
        
    #1.Add Contact
    def add_contact(self):
        name = input("Enter name: ")
        mobile = input("Enter mobile number: ")
        mail = input("Enter email: ")
        self.contacts[name] = {"mobile": mobile, "mail": mail}
        print("Contact added successfully!\n")
        
    #2.Update Contact
    def update_contact(self):
        name = input("Enter name to update: ")
        if name in self.contacts:
            old_mobile = int(input("Enter old number"))
            print(f"Old Mobile Number: {old_mobile}")
            new_mobile = input("Enter new mobile number: ")
            self.contacts[name]["mobile"] = new_mobile
            print("Contact updated successfully!\n")
        else:
            print("Contact not found.\n")
            
    #3.View Contacts
    def view_contacts(self):
        if not self.contacts:
            print("No contacts found.\n")
        else:
            print("\nList of Contacts:")
            for name, details in self.contacts.items():
                print(f"Name: {name}, Mobile: {details['mobile']}, Email: {details['mail']}")
            print()

    #4.Remove Contact
    def remove_contact(self):
        name = input("Enter name to delete: ")
        if name in self.contacts:
            del self.contacts[name]
            print("Contact deleted successfully!\n")
        else:
            print("Contact not found.\n")

manager = ContactManager()

while True:
    
    
    print("----- Contact Management System -----")
    print("1. Add Contact")
    print("2. Update Contact")
    print("3. View Contacts")
    print("4. Remove Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        manager.add_contact()
    elif choice == '2':
        manager.update_contact()
    elif choice == '3':
        manager.view_contacts()
    elif choice == '4':
        manager.remove_contact()
    elif choice == '5':
        print("Thank You!")
        break
    else:
        print("Invalid choice. Try again.\n")
