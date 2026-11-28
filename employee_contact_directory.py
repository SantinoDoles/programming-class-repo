from datetime import datetime
import csv

def read_contacts():
    contacts = []
    with open("employee_contact_info.txt", "r") as file:
        for line in file:
            line = line.strip()
            contact = line.split()
            contacts.append(contact)
    return contacts

def display_contacts(contacts):
    print(f"{'Name':15}{'Email'}")
    for contact in contacts:
        print(f"{contact[0]:15}{contact[1]}")

def write_contacts(contacts):
    filename = input("Enter the desired CSV filename: ")
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(contacts)

def edit_contact(contacts):
    for index, contact in enumerate(contacts):
        print(f"{index}: {contact[0]:15}{contact[1]}")

    while True:
        try:
            index = int(input("Select an employee number (-1 to cancel): "))
           
            if index == -1:
                print("Edit cancelled.")
                return
            if 0 <= index < len(contacts):
                break
            else:
                print("Invalid employee number.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    print("Selected employee:")
    print(f"Name: {contacts[index][0]}")
    print(f"Email: {contacts[index][1]}")
    contacts[index][0] = input("Enter the new name: ")
    contacts[index][1] = input("Enter the new email: ")
    print("Employee information updated.")

def delete_contact(contacts):
    for index, contact in enumerate(contacts):
        print(f"{index}: {contact[0]:15}{contact[1]}")

    while True:
        try:
            index = int(input("Select an employee number to delete (-1 to cancel): "))
            if index == -1:
                print("Deletion cancelled.")
                return
            
            if 0 <= index < len(contacts):
                break
            else:
                print("Invalid employee number.")

        except ValueError:
            print("Invalid input. Please enter a number.")
    print(f"Removing employee: {contacts[index][0]}")
    del contacts[index]

def display_menu():
    print("\nEmployee Directory Menu")
    print("1. Edit employee")
    print("2. Save to CSV and exit")
    print("3. Exit without saving")
    print("4. Delete employee")

def main():
    print("Employee Contact Directory")
    start_time = datetime.now()
    print(f"Start Time: {start_time.strftime('%m/%d/%y %I:%M:%S %p')}")
    contacts = read_contacts()
    while True:
        display_contacts(contacts)
        display_menu()
        try:
            choice = int(input("Enter your selection: "))

            if choice == 1:
                edit_contact(contacts)
            elif choice == 2:
                write_contacts(contacts)
                break
            elif choice == 3:
                break
            elif choice == 4:
                delete_contact(contacts)
            else:
                print("Invalid selection. Please try again.")

        except ValueError:
            print("Invalid input. Please enter a number.")
    end_time = datetime.now()
    print(f"End Time: {end_time.strftime('%m/%d/%y %I:%M:%S %p')}")
    print("Written by: Santino Doles")

if __name__ == "__main__":
    main()