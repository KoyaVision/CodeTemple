"""Module 2 stretch challenge: The Dunder Methods Deep Dive."""


class Book:
    """A library book with a page count and a checkout status."""

    def __init__(self, title, author, year, pages):
        if type(year) is not int or year <= 0:
            raise ValueError("Year must be a positive integer.")
        if type(pages) is not int or pages < 0:
            raise ValueError("Pages must be a nonnegative integer.")

        self.title = title
        self.author = author
        self.year = year
        self.pages = pages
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

    def __eq__(self, other):
        # Two editions count as the same book if title and author match.
        if not isinstance(other, Book):
            return NotImplemented
        return self.title == other.title and self.author == other.author

    def __lt__(self, other):
        # sorted() uses < to decide which title comes first.
        if not isinstance(other, Book):
            return NotImplemented
        return self.title.casefold() < other.title.casefold()

    def __len__(self):
        return self.pages

    def __contains__(self, keyword):
        # Match any part of the title, regardless of capitalization.
        return keyword.casefold() in self.title.casefold()


def main():
    # Sample catalog records for the demonstration.
    python_book = Book("Python in Practice", "Avery Cole", 2023, 320)
    new_edition = Book("Python in Practice", "Avery Cole", 2025, 352)
    books = [
        python_book,
        Book("Building a Catalog", "Maya Chen", 2024, 180),
        Book("A Guide to Data", "Sam Ellis", 2022, 240),
    ]

    print("Same title and author:", python_book == new_edition)
    print("Page count:", len(python_book))
    print("Contains 'practice':", "practice" in python_book)

    # No sorting key is needed because Book defines __lt__.
    sorted_books = sorted(books)
    print("\nBooks in alphabetical order:")
    for book in sorted_books:
        print(f"{book.title} by {book.author} ({len(book)} pages)")

    assert python_book == new_edition
    assert python_book != Book("Python in Practice", "Sam Ellis", 2023, 320)
    assert len(python_book) == 320
    assert "practice" in python_book
    assert "Avery" not in python_book
    assert [book.title for book in sorted_books] == [
        "A Guide to Data", "Building a Catalog", "Python in Practice"
    ]


if __name__ == "__main__":
    main()
