"""Module 2 practice exercise: Build a Library Catalog."""


class Book:
    """A physical book can be on loan to one reader at a time."""

    def __init__(self, title, author, year):
        if type(year) is not int or year <= 0:
            raise ValueError("Year must be a positive integer.")

        self.title = title
        self.author = author
        self.year = year
        self.checked_out = False

    def check_out(self):
        if self.checked_out:
            return False
        self.checked_out = True
        return True

    def return_book(self):
        if not self.checked_out:
            return False
        self.checked_out = False
        return True

    def is_available(self):
        return not self.checked_out

    def __repr__(self):
        status = "Available" if self.is_available() else "Checked out"
        return f"{self.title} by {self.author} ({self.year}) - {status}"


class EBook(Book):
    """An e-book stays available even when other readers borrow it."""

    def __init__(self, title, author, year, file_size_mb):
        super().__init__(title, author, year)
        self.file_size_mb = file_size_mb
        self.checked_out = 0  # Count active loans for this e-book.

    def check_out(self):
        self.checked_out += 1
        return True

    def return_book(self):
        if self.checked_out == 0:
            return False
        self.checked_out -= 1
        return True

    def is_available(self):
        return True

    def __repr__(self):
        return (
            f"{super().__repr__()} | {self.file_size_mb} MB"
            f" | Active loans: {self.checked_out}"
        )


class Catalog:
    """Store physical books and e-books in the same collection."""

    def __init__(self):
        self.books = []

    def add_book(self, book):
        if not isinstance(book, Book):
            raise TypeError("The catalog accepts Book and EBook objects.")
        self.books.append(book)

    def search_by_author(self, author):
        name = author.strip().casefold()
        return [book for book in self.books if book.author.casefold() == name]

    def search_by_title(self, keyword):
        keyword = keyword.casefold()
        return [book for book in self.books if keyword in book.title.casefold()]

    def get_available(self):
        return [book for book in self.books if book.is_available()]

    def summary(self):
        available = len(self.get_available())
        print(f"\nCatalog summary: {available} of {len(self.books)} books available")
        for book in self.books:
            print(f"  {book}")


def main():
    catalog = Catalog()
    catalog.add_book(Book("Python Crash Course", "Eric Matthes", 2019))
    catalog.add_book(Book("Clean Code", "Robert Martin", 2008))
    catalog.add_book(EBook("AI Engineering", "Chip Huyen", 2025, 15.2))

    # Search for a word in the title, regardless of capitalization.
    results = catalog.search_by_title("python")
    print(results)
    assert results == [catalog.books[0]]
    assert catalog.search_by_title("RaSh") == results
    assert catalog.search_by_author("chip huyen") == [catalog.books[2]]

    # Checking out a physical book removes it from the available list.
    catalog.books[0].check_out()
    available = catalog.get_available()
    print(f"Available: {len(available)} books")
    assert available == [catalog.books[1], catalog.books[2]]
    catalog.summary()

    # Return the physical book and test two simultaneous e-book loans.
    catalog.books[0].return_book()
    assert catalog.books[0].is_available()
    ebook = catalog.books[2]
    ebook.check_out()
    ebook.check_out()
    assert ebook.checked_out == 2
    assert ebook in catalog.get_available()
    ebook.return_book()
    assert ebook.checked_out == 1
    ebook.return_book()
    assert ebook.checked_out == 0
    print("\nAll catalog checks passed.")


if __name__ == "__main__":
    main()
