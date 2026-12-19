books = {
    101: {"title": "Python Basics", "available": True},
    102: {"title": "Django", "available": True}
}

def issue_book():
    try:
        book_id = int(input("Enter Book ID: "))

        book = books[book_id]

        if book["available"]:
            book["available"] = False
            print("Issued book ",book_id)
        else:
            print("Book already issued")

    except ValueError:
        print("Enter valid Book ID")
    

    except KeyError:
        print("Book not found")
    

def return_book():
    try:
        book_id = int(input("Enter Book ID: "))

        book = books[book_id]
        if not book["available"]:
            book["available"] = True
            print("Returned:", book["title"])
        else:
            print("Book available")
    except ValueError:
        print("Invalid ID")
    

    except KeyError:
        print("Book not found")
        

issue_book()
return_book()