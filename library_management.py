from database import create_table
create_table()
import sqlite3
from tkinter import *
from tkinter.ttk import Treeview
window = Tk()
window.title("Library Management System")
window.geometry("1000x600")
window.configure(bg="#f5f7fa")


blue_frame = Frame(window, bg="#2c3e50")
blue_frame.pack(fill=X)

l1 = Label(
    blue_frame,
    text="Library Management System",
    bg="#2c3e50",
    fg="white",
    height=2,
    font=("Segoe UI", 18, "bold")
)
l1.pack()



# Create two frames
left_frame = Frame(window,bg ="#f5f7fa",bd=5, width=450, height=300)
right_frame = Frame(window,bg= '#f5f7fa',bd=0)


# Pack the frames into the window
left_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=20, pady=20)
right_frame.pack(side=RIGHT, fill=BOTH, expand=True, padx=20, pady=20)


#gray_frame 1
gray_frame = Frame(left_frame, bg='#e6eff0', width=450, height=250)
gray_frame.pack(anchor=N,padx=0, pady=20)


#gray_frame 2
gray_frame2 = Frame(left_frame, bg='#e6eff0', width=450, height=100,bd=10)
gray_frame2.pack(padx=10, pady=0,ipady=10)

# Create a database connection
conn = sqlite3.connect('books.db')

# Create a cursor object
c = conn.cursor()

# Create the books table if it doesn't exist
c.execute('''CREATE TABLE IF NOT EXISTS books
             (title text, author text, year integer, isbn text)''')

# Function to add a book to the database
def add_book():
    title = title_entry.get()
    author = author_entry.get()
    year = year_entry.get()
    isbn = isbn_entry.get()
    c.execute("INSERT INTO books VALUES (?, ?, ?, ?)", (title, author, year, isbn))
    
    conn.commit()
    clear_entries()
    view_all_books()

# Function to update a book in the database
def update_book():
    selected_book = tree.focus()
    values = tree.item(selected_book, 'values')
    if not values:
        return
    title = title_entry.get()
    author = author_entry.get()
    year = year_entry.get()
    isbn = isbn_entry.get()
    c.execute("UPDATE books SET title=?, author=?, year=?, isbn=? WHERE title=? AND author=? AND year=? AND isbn=?",
              (title, author, year, isbn, values[0], values[1], values[2], values[3]))
    conn.commit()
    clear_entries()
    view_all_books()
# Function to delete a book from the database
def delete_book():
    selected_book = tree.focus()
    values = tree.item(selected_book, 'values')
    if not values:
        return
    c.execute("DELETE FROM books WHERE title=? AND author=? AND year=? AND isbn=?",
              (values[0], values[1], values[2], values[3]))
    conn.commit()
    clear_entries()
    view_all_books()
def clear_entries():
    title_entry.delete(0, END)
    author_entry.delete(0, END)
    year_entry.delete(0, END)
    isbn_entry.delete(0, END)
# Function to view all books in the database
def view_all_books():
    tree.delete(*tree.get_children())
    for row in c.execute("SELECT * FROM books"):
        tree.insert("", END, values=row)

# Function to search for a book in the database
def search_books():
    tree.delete(*tree.get_children())
    title = title_entry.get()
    author = author_entry.get()
    year = year_entry.get()
    isbn = isbn_entry.get()
    for row in c.execute("SELECT * FROM books WHERE title=? OR author=? OR year=? OR isbn=?",
                         (title, author, year, isbn)):
        tree.insert("", END, values=row)


    
def issue():
    # Create a new window for issuing a book
    issue_window = Toplevel(window)
    issue_window.title("Issue a Book")
    
    # Create labels and entry widgets for member name and book title
    member_label = Label(issue_window, text="Member Name:")
    member_label.grid(row=0, column=0, padx=5, pady=5, sticky=W)
    member_entry = Entry(issue_window, width=30)
    member_entry.grid(row=0, column=1, padx=5, pady=5)
    
    book_label = Label(issue_window, text="Book Title:")
    book_label.grid(row=1, column=0, padx=5, pady=5, sticky=W)
    book_entry = Entry(issue_window, width=30)
    book_entry.grid(row=1, column=1, padx=5, pady=5)
    
    # Create a button to issue the book
    issue_button = Button(issue_window, text="Issue Book", width=15, command=lambda: issue_book(member_entry.get(), book_entry.get()))
    issue_button.grid(row=2, column=1, padx=5, pady=5)
    issue_button1 = Button(issue_window, text="Issue list", width=15, command=view_all_issue_book)
    issue_button1.grid(row=2, column=0, padx=5, pady=5)

    

def issue_book(member_name, book_title):
    # Open a connection to the database
    conn = sqlite3.connect("books.db")
    c = conn.cursor()

    # Check if the book is available to be issued
    c.execute("SELECT * FROM books WHERE title=?", (book_title,))
    book = c.fetchone()

    if book is None:
        print("Error: Book not found.")
        conn.commit()
        conn.close()
    else:
        with open("issueBOOK",'a') as f:
            f.write(f"Book '{book_title}' issued to {member_name}\n")
                  
        # Create a database connection
        conn1 = sqlite3.connect('books_issue1.db')
        # Create a cursor object
        c1 = conn1.cursor()
        # Check if the book is available to be issued
        c1.execute('''CREATE TABLE IF NOT EXISTS books_issue
             (title text, member text)''')
        c1.execute("SELECT * FROM books_issue WHERE title=?", (book_title,))
        book = c1.fetchone()
#         if book is None:
#             print("Error: Book not found.")
#         else:
            # Update the database to reflect the book being issued
        c1.execute("UPDATE books_issue SET member=? WHERE title=?", (member_name, book_title))
#        
                    
        print(f"Book '{book_title}' issued to {member_name}.")
        conn1.commit()
             # Close the database connection
        conn1.close()
      

def view_all_issue_book():
    with open("issueBOOK",'r')as f:
        print("*"*10)
        print("The books Issued by:")
        print(f.read())
        print("*"*10)
        
#     a = []
#     conn1 = sqlite3.connect('books_issue1.db')
#         # Create a cursor object
#     c1 = conn1.cursor()
#     for row in c1.execute("SELECT * FROM books_issue"):
#         a.insert("", END, values=row)
#         print(a)
#     conn1.commit()
#     conn1.close()
    
    #ohhhh i didnt give allfatch method yaaaa fatch all ok yes sir thanx no sir 
    # Function to issue the book
    # Function to issue the book

#gray_fream 1 Label
g1_l1 = Label(gray_frame, text="Book Title", font=("Segoe UI", 11), bg="#e6eff0")

g1_l1.grid(row=0,column=0,padx=10, pady=15)

g1_l2 = Label(gray_frame,text="Author:")
g1_l2.grid(row=1,column=0,padx=10, pady=15)

g1_l3 = Label(gray_frame,text="Year:")
g1_l3.grid(row=2,column=0,padx=10, pady=15)

g1_l4= Label(gray_frame,text="ISBN:")
g1_l4.grid(row=3,column=0,padx=10, pady=15)


#gray_fream 1 Entry
title_entry = Entry(gray_frame, width=30, font=("Segoe UI", 10))

title_entry.grid(row=0,column=1)
author_entry = Entry(gray_frame)
author_entry.grid(row=1,column=1)
year_entry = Entry(gray_frame)
year_entry.grid(row=2,column=1)
isbn_entry = Entry(gray_frame)
isbn_entry.grid(row=3,column=1)

btn_style = {"font": ("Segoe UI", 10, "bold"), "bd": 0, "width": 12}

Button(gray_frame2, text="Display", command=view_all_books, bg="#3498db", fg="white", **btn_style).grid(row=0, column=0)
Button(gray_frame2, text="Search", command=search_books, bg="#9b59b6", fg="white", **btn_style).grid(row=0, column=1)
Button(gray_frame2, text="Add Book", command=add_book, bg="#2ecc71", fg="white", **btn_style).grid(row=0, column=2)
Button(gray_frame2, text="Issue", command=issue, bg="#f39c12", fg="white", **btn_style).grid(row=0, column=3)
Button(gray_frame2, text="Delete", command=delete_book, bg="#e74c3c", fg="white", **btn_style).grid(row=0, column=4)
Button(gray_frame2, text="Exit", command=window.destroy, bg="#7f8c8d", fg="white", **btn_style).grid(row=0, column=5)


#command = gray_frame2.destroy)


#Right side code
gray_frame3 = Frame(right_frame, bg="white",bd=5, width=300, height=280)
gray_frame3.pack(fill=BOTH, expand=True)


from tkinter.ttk import Style

style = Style()
style.theme_use("default")
style.configure("Treeview",
    background="white",
    foreground="black",
    rowheight=28,
    fieldbackground="white",
    font=("Segoe UI", 10)
)
style.configure("Treeview.Heading",
    font=("Segoe UI", 11, "bold")
)



tree = Treeview(gray_frame3,column=['BookTitle','Author',"Year",'ISBN'],show="headings")
tree.column('BookTitle', minwidth=0, width=180)
tree.column('Author', minwidth=0, width=140)
tree.column('Year', minwidth=0, width=80)
tree.column('ISBN', minwidth=0, width=120)
tree.heading('BookTitle',text='BookTitle')
tree.heading('Author',text="Author")
tree.heading('Year',text='Year')
tree.heading('ISBN',text="ISBN")
tree.pack(fill=BOTH, expand=1)

# Display the window
window.mainloop()
