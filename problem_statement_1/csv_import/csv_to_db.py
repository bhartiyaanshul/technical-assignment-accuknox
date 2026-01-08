import sqlite3
import csv

conn = sqlite3.connect('users.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT UNIQUE
    )
''')

with open('users.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            cursor.execute(
                'INSERT INTO users (id, name, email) VALUES (?, ?, ?)',
                (row['id'], row['name'], row['email'])
            )
            print(f"Inserted: {row['name']} ({row['email']})")
        except sqlite3.IntegrityError:
            print(f"Skipped: {row['name']} - Email already exists")

conn.commit()

cursor.execute('SELECT * FROM users')
rows = cursor.fetchall()

print(f"\nTotal users in database: {len(rows)}")
print("\nAll users:")
print(rows)

conn.close()
