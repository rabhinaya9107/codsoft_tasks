import json
print("Welcome to Contact Book Generator!")
try:
    with open("contacts.json","r") as file:
        contactlist=json.load(file)
except FileNotFoundError:
    contactlist=[]
answer="yes"
while answer=="yes":
    choose=input("Choose what you want to do (1. Add Contact, 2. View Contacts, 3. Search Contact, 4. Update Contact, 5. Delete Contact) Give the number: ")
    if choose=="1":
        name=input("Enter name: ")
        phone=input("Enter phone number: ")
        email=input("Enter email: ")
        address=input("Enter address: ")
        contactlist.append({"name": name.lower(), "phone": phone, "email":email, "address": address})
    elif choose=="2":
        if not contactlist:
            print("No contacts added yet.")
        else:
            for ind,item in enumerate(contactlist):
                print(f"{ind+1} - ({item['name']}, {item['phone']})")
    elif choose=="3":
        name=input("Enter the name to search: ").lower()
        if not contactlist:
            print("No contacts added yet. ")
        else: 
            found=False
            for items in contactlist:
                if name in items["name"]:
                    print(items)
                    found=True
            if not found: 
                print("Name not found in the contact book.")
    elif choose=="4":
        name=input("Enter the contact name to be updated: ").lower()
        if not contactlist:
            print("No contacts added yet. ")
        else:
            found=False
            for items in contactlist:
                if name in items["name"]:
                    found=True
                    tochange=input("What do you want to change? (1. name, 2. phone, 3. email, 4. address)Enter the number: ")
                    if tochange=="1":
                        newname=input("Enter the new name to be added: ")
                        items["name"]=newname
                    elif tochange=="2":
                        newphone=input("Enter the new number: ")
                        items["phone"]=newphone
                    elif tochange=="3":
                        newemail=input("Enter the new email: ")
                        items["email"]=newemail
                    elif tochange=="4":
                        newaddress=input("Enter the new address: ")
                        items["address"]=newaddress
            if not found:
                print("Contact not found. ")
    elif choose=="5":
        name=input("Enter the contact name to be deleted: ").lower()
        if not contactlist:
            print("No contacts yet. ")
        else:
            found=False
            for items in contactlist:
                if name in items["name"]:
                    contactlist.remove(items)
                    found=True
                    break
            if not found:
                print("Contact not found. ")
    else:
        print("Invalid Choice. Enter a number from 1 to 5. ")
    answer=input("Do you want to continue? (yes/no): ")
with open("contacts.json","w") as file:
    json.dump(contactlist, file)
print("Thank you for using the Contact Book!")
