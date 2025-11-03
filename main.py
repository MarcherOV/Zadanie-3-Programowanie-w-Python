# main.py
# --------------------------
# Główny program obsługujący bibliotekę
# --------------------------

from library import Book, Library

def main():
    """Prosty interfejs tekstowy do zarządzania biblioteką."""
    library = Library()

    while True:
        print("\n=== MENU BIBLIOTEKI ===")
        print("1. Dodaj książkę")
        print("2. Wyświetl wszystkie książki")
        print("3. Wypożycz książkę")
        print("4. Zwróć książkę")
        print("5. Wyszukaj książkę")
        print("6. Zakończ program")

        choice = input("Wybierz opcję (1–6): ")

        if choice == "1":
            title = input("Podaj tytuł: ")
            author = input("Podaj autora: ")
            year = input("Podaj rok wydania: ")
            book = Book(title, author, year)
            library.add_book(book)

        elif choice == "2":
            library.list_books()

        elif choice == "3":
            title = input("Podaj tytuł książki do wypożyczenia: ")
            library.borrow_book(title)

        elif choice == "4":
            title = input("Podaj tytuł książki do zwrotu: ")
            library.return_book(title)

        elif choice == "5":
            query = input("Podaj tytuł lub autora: ")
            library.search_books(query)

        elif choice == "6":
            print("Zapisuję dane i zamykam program...")
            library.save_to_file()
            print("Dziękujemy za skorzystanie z biblioteki!")
            break

        else:
            print("Niepoprawny wybór. Spróbuj ponownie.")

if __name__ == "__main__":
    main()
2