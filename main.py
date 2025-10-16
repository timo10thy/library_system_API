from fastapi import FastAPI 
from pydantic import BaseModel
#class
class Records(BaseModel):
    title: str
    author: str
    year: int
#instance 
app = FastAPI()
#empty list
books = []

#book id
ids_counter = 1

# function genarator for ids 
def genarate_ids():
    global ids_counter
    counter = ids_counter
    ids_counter +=1
    return counter


@app.get("/")
def greeting():
    return {
        "message":"welcome to records book"
    }

#post method to add book
@app.post("/post")
def add_book(post:Records):
    for book in books:
        if book.title == post.title and book.author == post.author and book.year == post.year:
            return {"message":"Book exits"}
    new_book = {
                "id": genarate_ids(),
                "title":post.title,
                "author": post.author,
                "year": post.year
            }
    books.append(new_book)
  
    return {"message": "Book added successfully", "book": new_book}


#get just a book
@app.get("/post/{id}")
def get_books(id:int):
    for book in books:
        if book["id"] == id:
            return book
    return {
        "message": "Book not found"
    }
#update
@app.put("/post/{id}")
@app.put("/post/{id}")
def updates(id: int, post: Records):
    for book in books:
        if book["id"] == id:
            book["title"] = post.title
            book["author"] = post.author
            book["year"] = post.year
            return {
                "message": "Book updated successfully",
                "updated_book": book
            }        
    return {"message": "Book not found"}

#delete
@app.delete("/delete/{id}")
def delete(id:int):
    for book in books:
        if book["id"] == id:
            books.remove(book)
            return {"message": f"book with id {id},deleted successfully",
                    "deleted_book":book
            }

    return {"message": "book not found"}

#all books
@app.get("/books")
def get_all_books():
    if not books:
        return {"message": "No books available"}
    return {"books": books}
