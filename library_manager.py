import datetime

# The list to hold all book dictionaries
l = []

def display_books(l):
    if not l:
        print("No books in the library.")
        return
    for book in l:
        print(f"Name: {book['name']}, Author: {book['author']}, Year: {book['year']}")

def add_new_book(l):
    name = input("Enter book name: ")
    author = input("Enter book author: ")
    while True:
        try:
            year = int(input("Enter year of publication: "))
            # Basic validation to ensure the year is reasonable
            if year > datetime.datetime.now().year or year < 0:
                print("Please enter a valid year.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a numeric year.")
    book = {
        'name': name,
        'author': author,
        'year': year
    }
    l.append(book)
    print(f"Book '{name}' added successfully.")

def calculate_oldest_book_age(l):
    if not l:
        print("No books in the library to calculate age.")
        return

    current_year = datetime.datetime.now().year
    
    # Initialize oldest_book with the first item in the list
    oldest_book = l[0]
    
    # Iterate through the rest of the list to find the oldest book
    for book in l:
        if book['year'] < oldest_book['year']:
            oldest_book = book
            
    age = current_year - oldest_book['year']
    print(f"The oldest book is '{oldest_book['name']}' published in {oldest_book['year']}, which is {age} years old.")

# Main program loop
while True:
    print("\nLibrary Menu:")
    print("1. Add a new book")
    print("2. Display all books")
    print("3. Calculate oldest book age")
    print("4. Exit")
    choice = input("Enter your choice: ")
    
    if choice == '1':
        add_new_book(l)
    elif choice == '2':
        display_books(l)
    elif choice == '3':
        calculate_oldest_book_age(l)
    elif choice == '4':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")