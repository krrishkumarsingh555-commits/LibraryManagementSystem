from data import library

def issue_book():
    book_id = input("Book ID: ")

    if book_id not in library:
        print("Book not found\n")
        return

    if library[book_id][2] == False:
        print("Already issued\n")
        return

    name = input("Student name: ")
    days = int(input("Days: "))
    today = int(input("Enter today's day number: "))

    library[book_id][2] = False
    library[book_id][3] = name
    library[book_id][4] = today
    library[book_id][5] = days

    print("Book issued\n")