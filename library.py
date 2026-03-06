def show_version():
    with open("version.txt","r") as f:
        print("Library Management System",f.read())

def show_books():
    with open("books.txt","r") as f:
        print("\nAvailable Books:")
        print(f.read())
def add_book(book):
    with open("books.txt","a") as f:
        f.write(book + "\n")
    print(book,"added successfully")

add_book("Computer Networks")
def issue_book(book):
    print(book,"issued successfully")

issue_book("Python Programming")

show_version()
show_books()
