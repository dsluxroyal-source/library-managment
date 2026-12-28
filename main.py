
import sqlite3
import tkinter as tk

# Database Connection
connection = sqlite3.connect("library.db")
connection.execute("PRAGMA foreign_keys = ON")

cur = connection.cursor()

# Create Tables
cur.executescript("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        category TEXT,
        quantity INTEGER,
        publisher TEXT,
        year INTEGER
    );

""")

connection.commit()


class Display:
    def __init__(self, master):
        self.master = master

    # Add Book
    def add_book(self):
        add_window = tk.Toplevel(self.master)
        add_window.title("Add Book")
        add_window.geometry("350x400")

        tk.Label(add_window, text="Book Title").pack()
        title_entry = tk.Entry(add_window)
        title_entry.pack()

        tk.Label(add_window, text="Author").pack()
        author_entry = tk.Entry(add_window)
        author_entry.pack()

        tk.Label(add_window, text="Category").pack()
        category_entry = tk.Entry(add_window)
        category_entry.pack()

        tk.Label(add_window, text="Quantity").pack()
        quantity_entry = tk.Entry(add_window)
        quantity_entry.pack()

        tk.Label(add_window, text="Publisher").pack()
        publisher_entry = tk.Entry(add_window)
        publisher_entry.pack()

        tk.Label(add_window, text="Year").pack()
        year_entry = tk.Entry(add_window)
        year_entry.pack()

        def save_book():
            title = title_entry.get()
            author = author_entry.get()
            category = category_entry.get()
            quantity = quantity_entry.get()
            publisher = publisher_entry.get()
            year = year_entry.get()

            cur.execute("""
                INSERT INTO books
                (title, author, category, quantity, publisher, year)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (title, author, category, quantity, publisher, year))

            connection.commit()

            print("Book added successfully!")

        save_button = tk.Button(
            add_window,
            text="Save Book",
            command=save_book
        )
        save_button.pack()

    # View Books
    def view_books(self):
        res = cur.execute("SELECT * FROM books")
        print(res.fetchall())

    # Search Book
    def search_book(self):
        search_window = tk.Toplevel(self.master)
        search_window.title("Search Book")
        search_window.geometry("350x200")

        tk.Label(search_window, text="Enter Book Title").pack()

        search_entry = tk.Entry(search_window)
        search_entry.pack()

        def search():
            book_title = search_entry.get()

            cur.execute(
                "SELECT * FROM books WHERE title = ?",
                (book_title,)
            )

            result = cur.fetchall()
            print(result)

        search_button = tk.Button(
            search_window,
            text="Search",
            command=search
        )
        search_button.pack()

    # Exit
    def exit_app(self):
        print("Exit selected")
        connection.close()
        self.master.destroy()


# Main Window
root = tk.Tk()
root.title("Library Management System")
root.geometry("400x500")

# Create Application Object
app = Display(root)

# Buttons
add_button = tk.Button(
    root,
    text="Add Book",
    command=app.add_book
)
add_button.pack()

view_button = tk.Button(
    root,
    text="View Books",
    command=app.view_books
)
view_button.pack()

search_button = tk.Button(
    root,
    text="Search Books",
    command=app.search_book
)
search_button.pack()


exit_button = tk.Button(
    root,
    text="Exit",
    command=app.exit_app
)
exit_button.pack()

# Start GUI
root.mainloop()
