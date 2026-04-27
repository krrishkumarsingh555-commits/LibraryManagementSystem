from data import library
from fine import fine

def return_book():
    book_id = input("Book ID: ")

    if book_id not in library:
        print("Book not found\n")
        return

    if library[book_id][2] == True:
        print("Book not issued\n")
        return

    today = int(input("Enter today's day number: "))

    issue_day = library[book_id][4]
    allowed = library[book_id][5]

    late = today - (issue_day + allowed)

    if late > 0:
        f = fine(late)
        print("Late by", late, "days")
        print("Fine = ₹", f)
    else:
        print("Returned on time")

    library[book_id][2] = True
    library[book_id][3] = ""

    print("Book returned\n")