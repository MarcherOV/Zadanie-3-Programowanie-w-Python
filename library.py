# library.py
# --------------------------
# Definicje klas Book i Library
# --------------------------

import json
import os


class Book:
    """Reprezentuje pojedynczą książkę w bibliotece."""

    def __init__(self, title, author, year, is_available=True):
        """Inicjalizacja danych książki."""
        self.title = title
        self.author = author
        self.year = year
        self.is_available = is_available

    def borrow_book(self):
        """Wypożyczenie książki, jeśli jest dostępna."""
        if self.is_available:
            self.is_available = False
            return f"📖 Książka '{self.title}' została wypożyczona."
        return f"Książka '{self.title}' jest już wypożyczona."

    def return_book(self):
        """Zwrócenie książki do biblioteki."""
        if not self.is_available:
            self.is_available = True
            return f"Książka '{self.title}' została zwrócona."
        return f"Książka '{self.title}' już znajduje się w bibliotece."

    def to_dict(self):
        """Zamienia obiekt Book na słownik (do zapisu w JSON)."""
        return {
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "is_available": self.is_available
        }

    @staticmethod
    def from_dict(data):
        """Tworzy obiekt Book z danych wczytanych z pliku JSON."""
        return Book(
            title=data["title"],
            author=data["author"],
            year=data["year"],
            is_available=data.get("is_available", True)
        )

    def __str__(self):
        """Zwraca czytelną reprezentację książki."""
        status = "Dostępna" if self.is_available else "Wypożyczona"
        return f"{self.title} — {self.author} ({self.year}) [{status}]"


class Library:
    """Reprezentuje bibliotekę i operacje na zbiorze książek."""

    def __init__(self, filename="library_data.json"):
        """Inicjalizacja biblioteki i próba wczytania danych z pliku."""
        self.filename = filename
        self.books = []
        self.load_from_file()

    def add_book(self, book):
        """Dodaje książkę do biblioteki."""
        self.books.append(book)
        self.save_to_file()
        print(f"Dodano książkę: {book.title}")

    def list_books(self):
        """Wyświetla wszystkie książki w bibliotece."""
        if not self.books:
            print("Brak książek w bibliotece.")
        else:
            print("\n📘 Lista książek:")
            for i, book in enumerate(self.books, 1):
                print(f"{i}. {book}")

    def search_books(self, query):
        """Wyszukuje książki po tytule lub autorze."""
        found = [
            book for book in self.books
            if query.lower() in book.title.lower() or query.lower() in book.author.lower()
        ]
        if not found:
            print(f"Nie znaleziono książek dla: '{query}'.")
        else:
            print(f"\nWyniki wyszukiwania dla: '{query}'")
            for i, book in enumerate(found, 1):
                print(f"{i}. {book}")

    def borrow_book(self, title):
        """Wypożycza książkę o podanym tytule."""
        for book in self.books:
            if book.title.lower() == title.lower():
                print(book.borrow_book())
                self.save_to_file()
                return
        print(f"Nie znaleziono książki o tytule '{title}'.")

    def return_book(self, title):
        """Zwraca książkę o podanym tytule."""
        for book in self.books:
            if book.title.lower() == title.lower():
                print(book.return_book())
                self.save_to_file()
                return
        print(f"Nie znaleziono książki o tytule '{title}'.")

    def save_to_file(self):
        """Zapisuje stan biblioteki do pliku JSON."""
        data = [book.to_dict() for book in self.books]
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def load_from_file(self):
        """Wczytuje dane o książkach z pliku JSON (jeśli istnieje)."""
        if os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.books = [Book.from_dict(item) for item in data]
            print(f"Wczytano dane z pliku '{self.filename}'.")
        else:
            print("Nie znaleziono pliku z danymi — utworzono pustą bibliotekę.")
