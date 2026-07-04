# Create a Contact Book App using Dictionary
print("Contact Book App")

# Create Dictionary
my_contacts = {}

# Menu
while True:
    print("\nMain Menu")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contacts")
    print("6. Exit")

    choice = input("Please choose an option (1/2/3/4/5/6): ")

    # Add Contact
    if choice == "1":
        name = input("Enter Contact Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        address = input("Enter Address: ")

        my_contacts[name] = {
            "phone": phone,
            "email": email,
            "address": address
        }

        print("\nContact Added Successfully!")

     # View  Contacts
    elif choice == "2":
        if not my_contacts:
            print("\nNo Contacts Found!")
        else:
            print("\n-- Displaying All Contacts --")

            for name, details in my_contacts.items():
                print("\nContact Name:", name)
                print("Phone Number:", details["phone"])


    # Search Contact
    elif choice == "3":
        search = input("Enter Contact Name or Phone Number: ")

        found = False

        for name, details in my_contacts.items():
            if search == name or search == details["phone"]:
                print("\nContact Found")
                print("Name:", name)
                print("Phone:", details["phone"])
                print("Email:", details["email"])
                print("Address:", details["address"])
                found = True
                break

        if not found:
            print("\nContact Not Found!")

    # Update Contact
    elif choice == "4":
        name = input("Enter the Contact Name that you want to Update: ")

        if name in my_contacts:
            new_phone = input("Enter New Phone Number: ")
            new_email = input("Enter New Email: ")
            new_address = input("Enter New Address: ")

            my_contacts[name]["phone"] = new_phone
            my_contacts[name]["email"] = new_email
            my_contacts[name]["address"] = new_address

            print("\nContact Updated Successfully!")
        else:
            print("\nContact Not Found!")

    # Delete Contact
    elif choice == "5":
        name = input("Enter the Contact Name that you want to Delete: ")

        if name in my_contacts:
            del my_contacts[name]
            print("\nContact Deleted Successfully!")
        else:
            print("\nContact Not Found!")

    # Exit
    elif choice == "6":
        print("\nExiting the Application... Good Bye!")
        break

    else:
        print("Invalid Choice! Please choose from options (1/2/3/4/5/6).")


