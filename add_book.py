from data import library

def add_book():
    book_id = input("Book ID: ")

    if book_id in library:
        print("Book already exists\n")
        return

    title = input("Title: ")
    author = input("Author: ")

    library[book_id] = [title, author, True, "", 0, 0]

    print("Book added\n")
