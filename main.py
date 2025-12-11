# uc1
class Contact :
    def __init__(self,firstName,lastName,address,city,state,zip,phoneNo,email):
        self.firstName = firstName
        self.lastName = lastName
        self.address = address
        self.city = city
        self.state = state
        self.zip = zip
        self.phoneNo = phoneNo
        self.email = email
    def __str__(self): #this tells when we print how the print would look like
        return f"{self.firstName} {self.lastName} from {self.address} {self.city} {self.state}"  
    

class AddressBook:
    def __init__(self, name: str):
        self.name = name
        self.contacts = []

    def add_contact(self, first_name, last_name, address, city, state, zip_code, phone_no, email):
        for c in self.contacts:
            if c.firstName == first_name and c.lastName == last_name :
                print("This is a duplicate contact")
                return False
        contact = Contact(first_name, last_name, address, city, state, zip_code, phone_no, email)
        self.contacts.append(contact)
        print("Contact added:", contact)
        return contact

    def show_contacts(self):
        print(f"AddressBook '{self.name}' - total contacts: {len(self.contacts)}")
        for c in self.contacts:
            print(" -", c)

    def edit_contact_phone(self, first_name, last_name, new_phone):
        for c in self.contacts:
            if c.first_name == first_name and c.last_name == last_name:
                c.phone_no = new_phone
                print("Contact number updated:", c)
                return True
        print("Contact not found")
        return False

    def delete_contact(self, first_name, last_name):
        for c in self.contacts:
            if c.first_name == first_name and c.last_name == last_name:
                self.contacts.remove(c)
                print("Removed contact:", c)
                return True
        print("Contact missing")
        return False


class AddressBookMgr:
    def __init__(self):
        self.books = {} 

    def create_book(self, name: str):
        if name in self.books:
            print("The book with this name already exists")
            return None
        book = AddressBook(name)
        self.books[name] = book
        print("Book created:", name)
        return book

    def delete_book(self, name: str):
        if name in self.books:
            del self.books[name]
            print("AddressBook deleted:", name)
            return True
        print("No such AddressBook.")
        return False

    def list_books(self):
        print("Available AddressBooks:")
        if not self.books:
            print("  (none)")
            return
        for name in self.books:
            print("  -", name)

    def get_book(self, name: str):
        return self.books.get(name)


# Ab1 = AddressBookMgr()
# Ab2 = AddressBookMgr()
# Ab1.create_book("Friends")
# Ab2.create_book("Work")
# Ab2.create_book("Chug")
# Ab2.list_books()
# contact1 = Contact("Shashwat","Srivastava","c/99","chennai","tamil nadu","603203","8328832570","Satyam31104@gmail.com")
# contact1.Add("prayagraj")
ab5 = AddressBook("Raja")
# ab5.add_contact("raja","singh","c/99","chennai","tamil nadu","603203","8328832570","raja@gmail.com")
# ab5.add_contact("raja","singh","c/99","chennai","tamil nadu","603203","8328832570","raja@gmail.com")
ab5.add_contact("pinku","singh","c/99","chennai","tamil nadu","603203","8328832570","raja@gmail.com")
ab5.add_contact("pinku","singh","c/99","chennai","tamil nadu","603203","8328832570","raja@gmail.com")
# ab5.show_contacts()
# print(ab5.name)

# # print(contact1)
# ab1 = AddressBook()
# ab1.Add_contact("raja","singh","c/99","chennai","tamil nadu","603203","8328832570","raja@gmail.com")
# ab1.Show_contact()
# ab1.Edit_contact("raja","singh")
# ab1.Show_contact()

