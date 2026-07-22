
import datetime 
books = {
    "Python Basics": True,
    "Data Structures": True,
    "Algorithms": True,
    "AI Fundamentals": True
}

def display_books():
    print("\nAvailable Books:")
    for title, available in books.items():
        if available:
            print(f" - {title}")

def borrow_book(title):
    if title in books and books[title]:
        books[title] = False
        print(f"You borrowed '{title}' on {datetime.date.today()}")
    else:
        print("Sorry, book not available.")

def return_book(title):
    if title in books and not books[title]:
        books[title] = True
        print(f"Returned '{title}' successfully.")
    else:
        print("Invalid return request.")
