import requests

def fetch_books(subject, limit=10):
    url = "https://openlibrary.org/search.json"
    params = {
        'subject': subject,
        'limit': limit,
        'fields': 'title,author_name,first_publish_year'
    }
    
    try:
        response = requests.get(url, params=params)
        docs = response.json().get('docs', [])
        books = []
        
        for doc in docs:
            title = doc.get('title')
            authors = doc.get('author_name', [])
            author = authors[0] if authors else 'Unknown'
            year = doc.get('first_publish_year')
            
            if title:
                books.append({
                    'title': title,
                    'author': author,
                    'publication_year': year
                })
        
        return books
    except Exception as e:
        print(f"Error: {e}")
        return []
