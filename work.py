# main.py
from library import Library

def menu():
    print("\n--- Library Menu📚🧾 ---")
    print("1. Display Books📕")
    print("2. Borrow Book📑")
    print("3. Return Book↩")
    print("4. Exit")

def main():
    lib = Library()

    while True:  
        menu()
        choice = input("Enter choice: ")

        if choice == "1":
            lib.display_books()
        elif choice == "2":
            title = input("Enter book title: ")
            lib.borrow_book(title)
        elif choice == "3":
            title = input("Enter book title: ")
            lib.return_book(title)
        elif choice == "4":
            print("Exiting Library System. Goodbye!😉")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
