#To add new contacts
contacts=[]
def add_new_contact():
    name=input("Enter your name:")
    phno=int(input("Enter your phone number:"))
    email=input("Enter your Email:")
    contact=[name,phno,email]
    contacts.append(contact)
    print('Successfully Added!')

#To view all contacts    
def view_all_contacts():
    if len(contacts)==0:
        print("No contacts is added!")
    else:
        print("\n -------all contacts---------")
        for i in range (len(contacts)):
            print("name:",contacts[i][0])
            print("phno:",contacts[i][1])
            print("email:",contacts[i][2])
            print("\n----------Thats All-------")

#The main menu
def main_menu():
    while True:
        print("------welcome,How can I help you?")
        print("1.Add a new contact")
        print("2.View all contacts")
        print("3.exit")
    
        c=input("Enter your choice:")

#calling the functions
        if (c=="1"):
            add_new_contact()
        elif(c=="2"):
            view_all_contacts()
        elif(c=="3"):
            print("Thank you! Have a nice day!")
            break
        else:
            print("Invalide choice,try again \n")
#calling the mainfuncion
main_menu()
     