from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

# Initialize Flask app
app = Flask(__name__)

# Configure database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db = SQLAlchemy(app)

# -------------------------
# Database Model
# -------------------------
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    category = db.Column(db.String(50))

    def to_dict(self):
        """Convert object data to dictionary"""
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "price": self.price,
            "quantity": self.quantity,
            "category": self.category
        }

# Create database file and tables
with app.app_context():
    db.create_all()


# -------------------------
# ROUTES
# -------------------------

# 🟢 Add a new book
@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid input"}), 400

    new_book = Book(
        title=data.get('title'),
        author=data.get('author'),
        price=data.get('price'),
        quantity=data.get('quantity'),
        category=data.get('category')
    )
    db.session.add(new_book)
    db.session.commit()
    return jsonify({"message": "Book added successfully"}), 201


# 🟡 Get all books (with search & filters)
@app.route('/books', methods=['GET'])
def get_books():
    # Get search/filter parameters from URL
    title = request.args.get('title', type=str)
    author = request.args.get('author', type=str)
    category = request.args.get('category', type=str)
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)

    # Start building the query
    query = Book.query

    # Apply filters dynamically
    if title:
        query = query.filter(Book.title.ilike(f"%{title}%"))
    if author:
        query = query.filter(Book.author.ilike(f"%{author}%"))
    if category:
        query = query.filter(Book.category.ilike(f"%{category}%"))
    if min_price is not None:
        query = query.filter(Book.price >= min_price)
    if max_price is not None:
        query = query.filter(Book.price <= max_price)

    # Execute query
    books = query.all()

    # Handle empty results
    if not books:
        return jsonify({"message": "No books found matching your search"}), 404

    # Return matched books
    return jsonify([book.to_dict() for book in books]), 200


# 🔵 Get book by ID
@app.route('/books/<int:id>', methods=['GET'])
def get_book(id):
    book = Book.query.get(id)
    if not book:
        return jsonify({"error": "Book not found"}), 404
    return jsonify(book.to_dict()), 200


# 🟠 Update book details
@app.route('/books/<int:id>', methods=['PUT'])
def update_book(id):
    book = Book.query.get(id)
    if not book:
        return jsonify({"error": "Book not found"}), 404

    data = request.get_json()
    book.title = data.get('title', book.title)
    book.author = data.get('author', book.author)
    book.price = data.get('price', book.price)
    book.quantity = data.get('quantity', book.quantity)
    book.category = data.get('category', book.category)

    db.session.commit()
    return jsonify({"message": "Book updated successfully"}), 200


# 🔴 Delete a book
@app.route('/books/<int:id>', methods=['DELETE'])
def delete_book(id):
    book = Book.query.get(id)
    if not book:
        return jsonify({"error": "Book not found"}), 404

    db.session.delete(book)
    db.session.commit()
    return jsonify({"message": "Book deleted successfully"}), 200


# 🟣 Home route
@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "message": "Welcome to the Bookstore REST API!",
        "endpoints": {
            "GET all books": "/books",
            "POST add book": "/books",
            "GET book by id": "/books/<id>",
            "PUT update book": "/books/<id>",
            "DELETE book": "/books/<id>"
        }
    })


# -------------------------
# Run the app
# -------------------------
if __name__ == '__main__':
    app.run(debug=True)
