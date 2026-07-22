# LIBRARAY MANGEMENT 
import datetime   

class Library:
    def __init__(self):
        # Dictionary to store books {title: available}
        self.books = {
            "Python Basics": True,
            "Data Structures": True,
            "Algorithms": True,
            "AI Fundamentals": True
        }

    def display_books(self):
        print("\nAvailable Books:")
        for title, available in self.books.items():
            if available:
                print(f" - {title}")

    def borrow_book(self, title):
        if title in self.books and self.books[title]:
            self.books[title] = False
            print(f"You borrowed '{title}' on {datetime.date.today()}")
        else:
            print("Sorry, book not available.")

    def return_book(self, title):
        if title in self.books and not self.books[title]:
            self.books[title] = True
            print(f"Returned '{title}' successfully.")
        else:
            print("Invalid return request.")
