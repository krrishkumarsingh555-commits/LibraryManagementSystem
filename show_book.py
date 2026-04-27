from data import library

def show_books():
    if library == {}:
        print("No books\n")
        return

    for i in library:
        book = library[i]

        if book[2] == True:
            status = "Available"
        else:
            status = "Issued to " + book[3]

        print(i, "-", book[0], "-", status)

    print()
