from api_client import fetch_books
from database import create_table, insert_books, get_all_books

create_table()

print("Fetching books from API...")
books = fetch_books('python', limit=10)

print(f"Fetched {len(books)} books")

print("Storing in database...")
insert_books(books)

print("\nBooks stored:")
stored_books = get_all_books()
print(stored_books)
