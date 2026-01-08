import sqlite3

def create_table():
    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY,
            title TEXT,
            author TEXT,
            publication_year INTEGER
        )
    ''')
    conn.commit()
    conn.close()

def insert_books(books):
    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()
    
    for book in books:
        cursor.execute(
            'INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)',
            (book['title'], book['author'], book['publication_year'])
        )
    
    conn.commit()
    conn.close()

def get_all_books():
    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM books')
    rows = cursor.fetchall()
    conn.close()
    return rows
