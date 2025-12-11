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
    def __init__(self):
        self.contacts = []

    def Add_contact(self,firstName,lastName,address,city,state,zip,phoneNo,email):
        contact = Contact(firstName,lastName,address,city,state,zip,phoneNo,email)
        self.contacts.append(contact)
        print("contact added:", contact)

    def Show_contact(self):
        print("Total contacts:", len(self.contacts))
        for c in self.contacts:
            print(c)

    def Edit_contact(self,firstName,lastName):
        found = False
        for c in self.contacts:
            if c.firstName == firstName and c.lastName == lastName:
                newPhone_no = input("Enter new number: ")
                c.phoneNo = newPhone_no
                print("Contact number updated")
                print("the new number is",c.phoneNo)
                found = True
                break
        if not found:
            print("The contact is not present") 

    def Delete_contact(self,firstName,lastName):
        found = False
        for c in self.contacts:
            if c.firstName == firstName and c.lastName == lastName:
                self.contacts.remove(c)
                print("Removed the contact")
                found = True
                break
        if not found:
            print("Contact missing")
# contact1 = Contact("Shashwat","Srivastava","c/99","chennai","tamil nadu","603203","8328832570","Satyam31104@gmail.com")
# contact1.Add("prayagraj")

# print(contact1)
ab1 = AddressBook()
ab1.Add_contact("raja","singh","c/99","chennai","tamil nadu","603203","8328832570","raja@gmail.com")
ab1.Show_contact()
ab1.Edit_contact("raja","singh")
ab1.Show_contact()


