from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": False
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": True
    },
    {
        "id": 6,
        "title": "FastAPI Basic",
        "author": "Nguyen Van A",
        "category": "web",
        "year": 2023,
        "is_available": True
    }
]

@app.get("/books/statistics")
def get_book_statistics():
    total = len(books)
    
    available = len([book for book in books if book["is_available"] == True])
    borrowed = len([book for book in books if book["is_available"] == False])
    
    return {
        "total_books": total,
        "available_books": available,
        "borrowed_books": borrowed
    }

@app.get("/books/categories")
def get_book_categories():
    all_categories = [book["category"] for book in books]
    
    unique_categories = list(set(all_categories))
    
    return {
        "categories": unique_categories
    }

@app.get("/books/latest")
def get_latest_book():
   
    if len(books) == 0:
        return {"message": "No books available"}
    
    latest_book = max(books, key=lambda x: x["year"])
    
    return latest_book