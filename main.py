import add_book
from show_book import show_books
from issue_books import issue_book
from return_book import return_book

while True:
    print("1 Add")
    print("2 Show")
    print("3 Issue")
    print("4 Return")
    print("5 Exit")

    ch = input("Choice: ")

    if ch == "1":
        add_book.add_book()
    elif ch == "2":
        show_books()
    elif ch == "3":
        issue_book()
    elif ch == "4":
        return_book()
    elif ch == "5":
        break
    else:
        print("Wrong choice\n")