
def choose_language():
    print("Choose language / Wybierz język:")
    print("1. Polski")
    print("2. English")

    choice = input("Wybierz / Choose: ")

    if choice == "1":
        return "pl"
    else:
        return "en"


def display_menu(language):
    if language == "pl":
        print("\nMenu książki kontaktów:")
        print("1. Dodaj kontakt")
        print("2. Wyświetl kontakt")
        print("3. Edytuj kontakt")
        print("4. Usuń kontakt")
        print("5. Wyświetl wszystkie kontakty")
        print("6. Liczba kontaktów")
        print("7. Wyjdź")
    else:
        print("\nContact Book Menu:")
        print("1. Add Contact")
        print("2. View Contact")
        print("3. Edit Contact")
        print("4. Delete Contact")
        print("5. List All Contacts")
        print("6. Contact Counter")
        print("7. Exit")


def add_contact(contact_book, language):
    if language == "pl":
        name = input("Podaj imię i nazwisko: ")
    else:
        name = input("Enter name: ")

    if name in contact_book:
        print("Taki kontakt już istnieje!" if language == "pl" else "Contact already exists!")
        return

    if language == "pl":
        phone = input("Podaj numer telefonu: ")
        email = input("Podaj email: ")
        address = input("Podaj adres: ")
        birthday = input("Podaj datę urodzenia (DD-MM-YYYY): ")
    else:
        phone = input("Enter phone: ")
        email = input("Enter email: ")
        address = input("Enter address: ")
        birthday = input("Enter birthday (DD-MM-YYYY): ")

    contact_book[name] = {
        "phone": phone,
        "email": email,
        "address": address,
        "birthday": birthday
    }

    print("Kontakt dodany pomyślnie!" if language == "pl" else "Contact added successfully!")


def view_contact(contact_book, language):
    name = input("Podaj nazwę kontaktu: " if language == "pl" else "Enter contact name: ")

    if name in contact_book:
        contact = contact_book[name]

        print(f"Imię: {name}" if language == "pl" else f"Name: {name}")
        print(f"Telefon: {contact['phone']}" if language == "pl" else f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}" if language == "pl" else f"Email: {contact['email']}")
        print(f"Adres: {contact['address']}" if language == "pl" else f"Address: {contact['address']}")
        print(f"Data urodzenia: {contact['birthday']}" if language == "pl" else f"Birthday: {contact['birthday']}")
    else:
        print("Nie znaleziono kontaktu!" if language == "pl" else "Contact not found!")


def edit_contact(contact_book, language):
    name = input("Podaj nazwę kontaktu do edycji: " if language == "pl" else "Enter contact name to edit: ")

    if name in contact_book:
        if language == "pl":
            phone = input("Nowy telefon (Enter, aby pozostawić bez zmian): ")
            email = input("Nowy email (Enter, aby pozostawić bez zmian): ")
            address = input("Nowy adres (Enter, aby pozostawić bez zmian): ")
            birthday = input("Nowa data urodzenia (Enter, aby pozostawić bez zmian): ")
        else:
            phone = input("New phone (Enter to keep unchanged): ")
            email = input("New email (Enter to keep unchanged): ")
            address = input("New address (Enter to keep unchanged): ")
            birthday = input("New birthday (Enter to keep unchanged): ")

        if phone == '':
            phone = contact_book[name]['phone']
        if email == '':
            email = contact_book[name]['email']
        if address == '':
            address = contact_book[name]['address']
        if birthday == '':
            birthday = contact_book[name]['birthday']

        contact_book[name] = {
            "phone": phone,
            "email": email,
            "address": address,
            "birthday": birthday
        }

        print("Kontakt zaktualizowany!" if language == "pl" else "Contact updated successfully!")
    else:
        print("Nie znaleziono kontaktu!" if language == "pl" else "Contact not found!")


def delete_contact(contact_book, language):
    name = input("Podaj nazwę kontaktu do usunięcia: " if language == "pl" else "Enter contact name to delete: ")

    if name in contact_book:
        del contact_book[name]
        print("Kontakt usunięty!" if language == "pl" else "Contact deleted successfully!")
    else:
        print("Nie znaleziono kontaktu!" if language == "pl" else "Contact not found!")


def list_all_contacts(contact_book, language):
    if not contact_book:
        print("Brak zapisanych kontaktów." if language == "pl" else "No contacts available.")
    else:
        for name, details in contact_book.items():
            print(f"Imię: {name}" if language == "pl" else f"Name: {name}")
            print(f"Telefon: {details['phone']}" if language == "pl" else f"Phone: {details['phone']}")
            print(f"Email: {details['email']}" if language == "pl" else f"Email: {details['email']}")
            print(f"Adres: {details['address']}" if language == "pl" else f"Address: {details['address']}")
            print(f"Data urodzenia: {details['birthday']}" if language == "pl" else f"Birthday: {details['birthday']}")
            print()


def contact_counter(contact_book, language):
    number = len(contact_book)

    if language == "pl":
        print(f"Liczba zapisanych kontaktów: {number}")
    else:
        print(f"Number of saved contacts: {number}")


contact_book = {}

language = choose_language()

while True:
    display_menu(language)

    choice = input("Wybierz opcję: " if language == "pl" else "Choose option: ")

    if choice == "1":
        add_contact(contact_book, language)

    elif choice == "2":
        view_contact(contact_book, language)

    elif choice == "3":
        edit_contact(contact_book, language)

    elif choice == "4":
        delete_contact(contact_book, language)

    elif choice == "5":
        list_all_contacts(contact_book, language)

    elif choice == "6":
        contact_counter(contact_book, language)

    elif choice == "7":
        print("Do widzenia!" if language == "pl" else "Goodbye!")
        break

    else:
        print("Nieprawidłowy wybór. Spróbuj ponownie." if language == "pl" else "Invalid choice. Please try again.")
