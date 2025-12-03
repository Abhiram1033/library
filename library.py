import sqlite3

DB_NAME = "library.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def setup_database():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            available INTEGER NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS members (
            member_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()




def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO books (title, author, available) VALUES (?, ?, 1)",
        (title, author)
    )
    conn.commit()
    conn.close()
    print(" Book added successfully!\n")


def add_member():
    name = input("Enter member name: ")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO members (name) VALUES (?)",
        (name,)
    )
    conn.commit()
    conn.close()
    print(" Member added successfully!\n")


def borrow_book():
    book_id = input("Enter book ID to borrow: ")
    member_id = input("Enter member ID: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT title, available FROM books WHERE book_id = ?", (book_id,))
    row = cur.fetchone()

    if row is None:
        print(" Book not found.\n")
    else:
        title, available = row
        if available == 0:
            print(f" '{title}' is already borrowed. You cannot borrow it.\n")
        else:
            cur.execute("UPDATE books SET available = 0 WHERE book_id = ?", (book_id,))
            conn.commit()
            print(f" '{title}' has been borrowed successfully!\n")

    conn.close()


def return_book():
    book_id = input("Enter book ID to return: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT title, available FROM books WHERE book_id = ?", (book_id,))
    row = cur.fetchone()

    if row is None:
        print(" Book not found.\n")
    else:
        title, available = row
        if available == 1:
            print(f"ℹ '{title}' is already marked as available.\n")
        else:
            cur.execute("UPDATE books SET available = 1 WHERE book_id = ?", (book_id,))
            conn.commit()
            print(f" '{title}' has been returned and is now available.\n")

    conn.close()


def show_available_books():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT book_id, title, author FROM books WHERE available = 1")
    rows = cur.fetchall()

    if not rows:
        print("No available books.\n")
    else:
        print("\n Available Books:")
        print("-" * 40)
        for book_id, title, author in rows:
            print(f"ID: {book_id} | {title} by {author}")
        print("-" * 40 + "\n")

    conn.close()


def show_borrowed_books():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT book_id, title, author FROM books WHERE available = 0")
    rows = cur.fetchall()

    if not rows:
        print("No borrowed books.\n")
    else:
        print("\n Borrowed Books:")
        print("-" * 40)
        for book_id, title, author in rows:
            print(f"ID: {book_id} | {title} by {author}")
        print("-" * 40 + "\n")

    conn.close()


def show_all_members():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT member_id, name FROM members")
    rows = cur.fetchall()

    if not rows:
        print("No members added yet.\n")
    else:
        print("\n Members:")
        print("-" * 30)
        for member_id, name in rows:
            print(f"ID: {member_id} | {name}")
        print("-" * 30 + "\n")

    conn.close()




def main():
    setup_database()

    while True:
        print(" Mini Library Management System")
        print("1. Add new book")
        print("2. Add new member")
        print("3. Borrow a book")
        print("4. Return a book")
        print("5. Show all available books")
        print("6. Show all borrowed books")
        print("7. Show all members")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            add_book()
        elif choice == "2":
            add_member()
        elif choice == "3":
            borrow_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            show_available_books()
        elif choice == "6":
            show_borrowed_books()
        elif choice == "7":
            show_all_members()
        elif choice == "8":
            print(" Bye!")
            break
        else:
            print(" Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
