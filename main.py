# main.py — simple / minimal AddressBook system in your style

class Contact:
    def __init__(self, firstName, lastName, address, city, state, zip, phoneNo, email):
        self.firstName = firstName
        self.lastName = lastName
        self.address = address
        self.city = city
        self.state = state
        self.zip = zip
        self.phoneNo = phoneNo
        self.email = email

    def __str__(self):
        return f"{self.firstName} {self.lastName} from {self.address} {self.city} {self.state}"


class AddressBook:
    def __init__(self, name: str):
        self.name = name
        self.contacts = []

    def add_contact(self, firstName, lastName, address, city, state, zip_code, phoneNo, email):
        # duplicate check by firstName + lastName
        for c in self.contacts:
            if c.firstName == firstName and c.lastName == lastName:
                print("This is a duplicate contact")
                return False
        contact = Contact(firstName, lastName, address, city, state, zip_code, phoneNo, email)
        self.contacts.append(contact)
        print("Contact added:", contact)
        return contact

    def show_contacts(self):
        print(f"AddressBook '{self.name}' - total contacts: {len(self.contacts)}")
        for c in self.contacts:
            print(" -", c)

    def edit_contact_phone(self, firstName, lastName, new_phone):
        for c in self.contacts:
            if c.firstName == firstName and c.lastName == lastName:
                c.phoneNo = new_phone
                print("Contact number updated:", c)
                return True
        print("Contact not found")
        return False

    def delete_contact(self, firstName, lastName):
        for c in self.contacts:
            if c.firstName == firstName and c.lastName == lastName:
                self.contacts.remove(c)
                print("Removed contact:", c)
                return True
        print("Contact missing")
        return False


class AddressBookMgr:
    def __init__(self):
        # map of book name -> AddressBook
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

    # UC-8: search across all books by city/state
    def search_by_city(self, city: str):
        city_lower = city.strip().lower()
        results = []  # list of tuples (bookName, Contact)
        for bookName, book in self.books.items():
            for c in book.contacts:
                if c.city and c.city.strip().lower() == city_lower:
                    results.append((bookName, c))

        # print results simply
        if not results:
            print("No contacts found in city:", city)
        else:
            print(f"Contacts in city '{city}':")
            for bookName, contact in results:
                print(f"  [{bookName}] {contact}")
        return results

    def search_by_state(self, state: str):
        state_lower = state.strip().lower()
        results = []
        for bookName, book in self.books.items():
            for c in book.contacts:
                if c.state and c.state.strip().lower() == state_lower:
                    results.append((bookName, c))

        if not results:
            print("No contacts found in state:", state)
        else:
            print(f"Contacts in state '{state}':")
            for bookName, contact in results:
                print(f"  [{bookName}] {contact}")
        return results



if __name__ == "__main__":
    mgr = AddressBookMgr()

    # create a couple of books
    friends = mgr.create_book("Friends")
    work = mgr.create_book("Work")

    # add contacts (duplicate check will stop duplicates)
    friends.add_contact("pinku", "singh", "c/99", "chennai", "tamil nadu", "603203", "8328832570", "pinku@gmail.com")
    friends.add_contact("pinku", "singh", "c/99", "chennai", "tamil nadu", "603203", "8328832570", "pinku@gmail.com")  # duplicate

    work.add_contact("raja", "singh", "x/10", "pune", "maharashtra", "411001", "9999999999", "raja@work.com")

    # show
    friends.show_contacts()
    work.show_contacts()

    # edit
    friends.edit_contact_phone("pinku", "singh", "6666666666")
    friends.show_contacts()

    # delete
    work.delete_contact("raja", "singh")
    work.show_contacts()

    # UC-8 searches across books
    mgr.search_by_city("chennai")
    mgr.search_by_state("tamil nadu")