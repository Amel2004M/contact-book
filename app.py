contacts = []

def add_contact(name, phone, email):
    contacts.append({"name": name, "phone": phone, "email": email})

def view_contacts():
    for contact in contacts:
        print(contact["name"], "-", contact["phone"], "-", contact["email"])

def find_contact(name):
    for contact in contacts:
        if contact["name"] == name:
            return contact
    return None

def delete_contact(name):
    global contacts
    contacts = [c for c in contacts if c["name"] != name]

# Test it:
add_contact("John", "0555123456", "john@example.com")
add_contact("Sara", "0666987654", "sara@example.com")

view_contacts()
print(find_contact("Sara"))
print(find_contact("Mike"))  # should be None

delete_contact("John")
view_contacts()