import requests
import sqlite3

# creating database table
def start_database():
    conection = sqlite3.connect('books.db')
    cur = conection.cursor()
    
    cur.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            publication_year INTEGER
        )
    ''')
    
    conection.commit()
    conection.close()

# geeting api data
def get_book(api_url):
    api_response = requests.get(api_url)
    result = api_response.json()
    book_lst = result['data']
    return book_lst

#Storeing data

def books_set(book_lst):
    conection = sqlite3.connect('books.db')
    cur = conection.cursor()
    
    # removing previous books
    cur.execute('DELETE FROM books')
    
    for book in book_lst:
        cur.execute('''
            INSERT INTO books (title, author, publication_year)
            VALUES (?, ?, ?)
        ''', (book['title'], book['author'], book['published']))
    
    conection.commit()
    conection.close()

# Step 4: Display Data from Database
def dis_books():
    conection = sqlite3.connect('books.db')
    cur = conection.cursor()
    
    cur.execute('SELECT * FROM books')
    books = cur.fetchall()
    
    for book in books:
        print(f"ID: {book[0]}, Title: {book[1]}, Author: {book[2]}, Year: {book[3]}")
    
    conection.close()

# Main execution
if __name__ == "__main__":
    api_url = "https://fakerapi.it/api/v1/books?_quantity=5"
    
    start_database()
    book_lst = get_book(api_url)
    books_set(book_lst)
    dis_books()