# BookstoreAPI

Simple Flask REST API for managing books.
## Run
# First create a new folder;I prefer to use D:drive rather than C:drive..And follow the below Steps.....
1. (optional) Create and activate a virtual environment:

```powershell
#To create the virtual environment:
python -m venv venv
#To activate the virtual environment:
venv\Scripts\activate
```

2. Install dependencies:

```powershell
pip install flask flask_sqlalchemy
```

3. Run the app:
 # Copy & Paste the exact code in the App.py file which is in my github account.
```powershell
python app.py
```

The API will be available at http://127.0.0.1:5000

## Endpoints

- GET /books - list all books
- POST /books - add a book
- GET /books/<id> - get a book by ID
- PUT /books/<id> - update a book
- DELETE /books/<id> - delete a book

## Add a book (examples)

JSON payload example:

```json
{
  "title": "The Pragmatic Programmer",
  "author": "Andrew Hunt and David Thomas",
  "price": 39.99,
  "quantity": 10,
  "category": "Software"
}
```

PowerShell example:

```powershell
$payload = @{
  title = 'The Pragmatic Programmer'
  author = 'Andrew Hunt and David Thomas'
  price = 39.99
  quantity = 10
  category = 'Software'
} | ConvertTo-Json

Invoke-RestMethod -Uri http://127.0.0.1:5000/books -Method Post -Body $payload -ContentType 'application/json'
```

curl example:

```bash
curl -X POST http://127.0.0.1:5000/books \
  -H "Content-Type: application/json" \
  -d '{"title":"The Pragmatic Programmer","author":"Andrew Hunt and David Thomas","price":39.99,"quantity":10,"category":"Software"}'
```

## Notes
- The POST /books endpoint validates required fields and numeric types. It returns 400 with error details on invalid input.
- On success the endpoint returns HTTP 201 with the created book JSON and Location header `/books/<id>`.
