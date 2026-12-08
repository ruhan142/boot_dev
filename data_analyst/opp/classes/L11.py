class Book:
    def __init__(self, title: str, author: str) -> None:
        self.title = title
        self.author = author


class Library:
    def __init__(self, name: str) -> None:
        self.name = name
        self.books: list[Book] = []

    def add_book(self, book: Book) -> None:
        self.books.append(book)

    def remove_book(self, book: Book) -> None:
        new_list: list[Book] = []
        for my_book in self.books:
            if my_book.title in book.title and my_book.author in book.author:
                continue
            new_list.append(my_book)
        self.books = new_list

    def search_books(self, search_string: str) -> list[Book]:
        search_list: list[Book] = []
        for book in self.books:
            if (
                    search_string.lower() in book.author.lower() or search_string.lower() in book.title.lower()
            ):
                search_list.append(book)

        return search_list
