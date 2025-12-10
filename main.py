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

contact1 = Contact("Shashwat","Srivastava","c/99","chennai","tamil nadu","603203","8328832570","Satyam31104@gmail.com")
print(contact1)
