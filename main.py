class Contact:
    def __init__(self, firstName, lastName, address, city, state, zip_code, phoneNo, email):
        self.firstName = firstName
        self.lastName = lastName
        self.address = address
        self.city = city
        self.state = state
        self.zip_code = zip_code
        self.phoneNo = phoneNo
        self.email = email

    def __str__(self):
        return f"{self.firstName} {self.lastName} from {self.address} {self.city} {self.state}"


class AddressBook:
    def __init__(self, name: str):
        self.name = name
        self.contacts = []

    def add_contact(self, firstName, lastName, address, city, state, zip_code, phoneNo, email):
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

    def search_by_city(self, city: str):
        city_lower = city.strip().lower()
        results = []
        for bookName, book in self.books.items():
            for c in book.contacts:
                if c.city and c.city.strip().lower() == city_lower:
                    results.append((bookName, c))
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

    def count_contacts_by_city(self, city: str):
        city_lower = city.strip().lower()
        count = 0
        for book in self.books.values():
            for c in book.contacts:
                if c.city and c.city.strip().lower() == city_lower:
                    count += 1
        print(f"Total contacts in city '{city}':", count)
        return count

    def count_contacts_by_state(self, state: str):
        state_lower = state.strip().lower()
        count = 0
        for book in self.books.values():
            for c in book.contacts:
                if c.state and c.state.strip().lower() == state_lower:
                    count += 1
        print(f"Total contacts in state '{state}':", count)
        return count

    def summary_count_by_city(self):
        summary = {}
        for book in self.books.values():
            for c in book.contacts:
                key = (c.city or "").strip().lower()
                if key == "":
                    continue
                summary[key] = summary.get(key, 0) + 1
        if not summary:
            print("No contacts to summarize by city")
        else:
            print("Summary - contacts by city:")
            for city, cnt in summary.items():
                print(f"  {city}: {cnt}")
        return summary

    def summary_count_by_state(self):
        summary = {}
        for book in self.books.values():
            for c in book.contacts:
                key = (c.state or "").strip().lower()
                if key == "":
                    continue
                summary[key] = summary.get(key, 0) + 1
        if not summary:
            print("No contacts to summarize by state")
        else:
            print("Summary - contacts by state:")
            for state, cnt in summary.items():
                print(f"  {state}: {cnt}")
        return summary


if __name__ == "__main__":
    mgr = AddressBookMgr()

    friends = mgr.create_book("Friends")
    work = mgr.create_book("Work")

    friends.add_contact("pinku", "singh", "c/99", "chennai", "tamil nadu", "603203", "8328832570", "pinku@gmail.com")
    friends.add_contact("pinku", "singh", "c/99", "chennai", "tamil nadu", "603203", "8328832570", "pinku@gmail.com")

    work.add_contact("raja", "singh", "x/10", "pune", "maharashtra", "411001", "9999999999", "raja@work.com")

    friends.show_contacts()
    work.show_contacts()

    friends.edit_contact_phone("pinku", "singh", "6666666666")
    friends.show_contacts()

    work.delete_contact("raja", "singh")
    work.show_contacts()

    mgr.search_by_city("chennai")
    mgr.search_by_state("tamil nadu")

    mgr.count_contacts_by_city("chennai")
    mgr.count_contacts_by_state("tamil nadu")

    mgr.summary_count_by_city()
    mgr.summary_count_by_state()